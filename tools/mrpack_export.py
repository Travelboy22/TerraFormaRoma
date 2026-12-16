# TerraFormaRoma, by Travelboy22.
# Builds a Modrinth modpack file (.mrpack) for testers: ATLauncher (Add Pack > from zip or URL), Prism and the Modrinth
# app all import it. Third-party mods are never bundled: each one is a download link (Modrinth CDN, the official FTB
# maven, or CurseForge's CDN) with its checksum. Only Travelboy22's own mods and a few third-party jars whose licenses
# allow it are bundled, and they come from a separate "bundle" zip so the git repository stays free of jars.
#
#   python -I tools/mrpack_export.py refresh <instance>
#       Reads the instance's mods/ and shaderpacks/, finds a download link for every third-party file and writes
#       docs/release/mrpack_index.json. Copies the jars that must be bundled into dist/bundle-<hash>.zip and records
#       that name in the index. Upload that zip to the GitHub release "pack-bundle" (it prints the gh command).
#   python -I tools/mrpack_export.py build <version> <output dir> [<bundle zip>]
#       Builds TerraFormaRoma-<version>.mrpack from the index, the repo's pack/ folder (configs, KubeJS, Liber
#       Coloni, options, resource and shader packs) and the bundle zip. This is what the GitHub workflow runs.
import hashlib, json, os, sys, urllib.parse, urllib.request, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REL = os.path.join(ROOT, 'docs', 'release')
INDEX = os.path.join(REL, 'mrpack_index.json')
sys.path.insert(0, HERE)
from cf_export import OWN_PREFIXES, BUNDLE_LICENSED  # noqa: E402  one list of what we may bundle

MC, NEOFORGE = '1.21.1', '21.1.265'
UA = {'User-Agent': 'TerraFormaRoma-pack-tool/1.0', 'Content-Type': 'application/json'}
FTB_MAVEN = 'https://maven.ftb.dev/releases/dev/ftb/mods/{a}/{v}/{a}-{v}.jar'
# Also bundled (license allows it, not on Modrinth): Diegesis by Pocky, MIT.
BUNDLE_EXTRA = {'diegesis-neoforge-1.21.1-1.0.0-beta.26.jar'}
# The pack's own files from the repo; everything else in an instance is the player's.
OVERRIDE_DIRS = ['config', 'kubejs', 'patchouli_books', 'resourcepacks', 'shaderpacks']
SKIP = ('.bak', 'sodium-fingerprint.json', 'xaeropatreon.txt')
TEXT = ('.json', '.toml', '.mcmeta', '.txt', '.md', '.lang', '.properties', '.cfg', '.js', '.snbt')


def hashes(path):
    data = open(path, 'rb').read()
    return hashlib.sha1(data).hexdigest(), hashlib.sha512(data).hexdigest(), len(data)


def modrinth_lookup(sha1s):
    req = urllib.request.Request('https://api.modrinth.com/v2/version_files', headers=UA, method='POST',
                                 data=json.dumps({'hashes': sha1s, 'algorithm': 'sha1'}).encode())
    found = json.load(urllib.request.urlopen(req, timeout=60))
    urls = {}
    for sha1, version in found.items():
        for f in version['files']:
            if f['hashes'].get('sha1') == sha1:
                urls[sha1] = f['url']
    return urls


def url_ok(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': UA['User-Agent']}, method='HEAD')
        return urllib.request.urlopen(req, timeout=30).status == 200
    except Exception:
        return False


def jar_contents(path):
    """Entry name -> sha1 of its bytes, ignoring the manifest (build dates differ between builds)."""
    with zipfile.ZipFile(path) as z:
        out = {}
        for n in z.namelist():
            if n.endswith('/') or n == 'META-INF/MANIFEST.MF':
                continue
            data = z.read(n)
            if n.endswith(TEXT):          # Windows builds write CRLF, GitHub's Linux builds LF: same file
                data = data.replace(b'\r\n', b'\n')
            out[n] = hashlib.sha1(data).hexdigest()
        return out


def own_link(f, local, ids):
    """Link one of our mods to its CurseForge file when that file has the same contents as the pack's jar."""
    fid = int(ids['file_id'])
    url = f'https://mediafilez.forgecdn.net/files/{fid // 1000}/{fid % 1000}/{urllib.parse.quote(ids["cf_name"])}'
    cache = os.path.join(ROOT, 'dist', 'cf-cache')
    os.makedirs(cache, exist_ok=True)
    dl = os.path.join(cache, f'{fid}.jar')
    if not os.path.exists(dl):
        req = urllib.request.Request(url, headers={'User-Agent': UA['User-Agent']})
        open(dl, 'wb').write(urllib.request.urlopen(req, timeout=120).read())
    if jar_contents(dl) != jar_contents(local):
        return None
    sha1, sha512, size = hashes(dl)
    return {'path': f'mods/{f}', 'hashes': {'sha1': sha1, 'sha512': sha512}, 'downloads': [url], 'fileSize': size}


def refresh(inst):
    cf = {c['file']: c for c in json.load(open(os.path.join(REL, 'cf_ids.json'), encoding='utf-8'))
          if c.get('file_id')}
    own = json.load(open(os.path.join(REL, 'own_ids.json'), encoding='utf-8')) \
        if os.path.exists(os.path.join(REL, 'own_ids.json')) else {}
    entries, bundle, missing = [], [], []
    files = []
    for folder in ('mods', 'shaderpacks'):
        d = os.path.join(inst, folder)
        for f in sorted(os.listdir(d)):
            if f.startswith('testbridge') or not f.endswith(('.jar', '.zip')):
                continue
            files.append((folder, f, os.path.join(d, f)))
    info = {f: hashes(p) for _, f, p in files}
    mr = modrinth_lookup([info[f][0] for _, f, _ in files])
    for folder, f, p in files:
        sha1, sha512, size = info[f]
        if folder == 'mods' and f.startswith(OWN_PREFIXES) and f in own:
            link = own_link(f, p, own[f])
            if link:
                entries.append(link)
                continue
            print(f'{f}: CurseForge copy differs from the pack jar, bundling it instead')
        if folder == 'mods' and (f.startswith(OWN_PREFIXES) or f in BUNDLE_LICENSED or f in BUNDLE_EXTRA):
            bundle.append((f, p))
            continue
        url = mr.get(sha1)
        if not url and f.startswith('ftb-'):
            art, _, ver = f[:-4].rpartition('-')
            cand = FTB_MAVEN.format(a=art, v=ver)
            url = cand if url_ok(cand) else None
        if not url and f in cf:
            fid = int(cf[f]['file_id'])
            cand = f'https://mediafilez.forgecdn.net/files/{fid // 1000}/{fid % 1000}/{urllib.parse.quote(f)}'
            url = cand if url_ok(cand) else None
        if not url:
            missing.append(f'{folder}/{f}')
            continue
        entries.append({'path': f'{folder}/{f}', 'hashes': {'sha1': sha1, 'sha512': sha512},
                        'downloads': [url], 'fileSize': size})
    if missing:
        raise SystemExit('no download link (add a CurseForge id to cf_ids.json or allow bundling):\n  '
                         + '\n  '.join(missing))
    h = hashlib.sha1()
    for f, p in sorted(bundle):
        h.update(f.encode()); h.update(open(p, 'rb').read())
    name = f'bundle-{h.hexdigest()[:12]}.zip'
    os.makedirs(os.path.join(ROOT, 'dist'), exist_ok=True)
    out = os.path.join(ROOT, 'dist', name)
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for f, p in sorted(bundle):
            z.write(p, 'mods/' + f)
    index = {'minecraft': MC, 'neoforge': NEOFORGE, 'bundle': name,
             'bundled': sorted(f for f, _ in bundle), 'files': entries}
    json.dump(index, open(INDEX, 'w', encoding='utf-8', newline='\n'), indent=1)
    print(f'{len(entries)} linked files, {len(bundle)} bundled jars -> {INDEX}\n{out}\n'
          f'upload it once:  gh release upload pack-bundle "{out}" --clobber'
          f'   (first time: gh release create pack-bundle --prerelease --title "Pack bundle" '
          f'--notes "Jars bundled into test .mrpack files" "{out}")')


def build(version, out_dir, bundle_zip=None):
    index = json.load(open(INDEX, encoding='utf-8'))
    mods_txt = {l.strip() for l in open(os.path.join(ROOT, 'docs', 'mods.txt'), encoding='utf-8') if l.strip()}
    have = {e['path'].split('/', 1)[1] for e in index['files'] if e['path'].startswith('mods/')} | set(index['bundled'])
    if mods_txt != have:
        raise SystemExit('mrpack_index.json is out of date with docs/mods.txt; run "refresh" on the instance.\n'
                         f'  only in mods.txt: {sorted(mods_txt - have)}\n  only in index: {sorted(have - mods_txt)}')
    bundle_zip = bundle_zip or os.path.join(ROOT, 'dist', index['bundle'])
    manifest = {'formatVersion': 1, 'game': 'minecraft', 'versionId': version, 'name': 'TerraFormaRoma',
                'summary': 'TerraFirmaCraft and Create in a Roman province (test build).',
                'files': index['files'], 'dependencies': {'minecraft': index['minecraft'],
                                                          'neoforge': index['neoforge']}}
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f'TerraFormaRoma-{version}.mrpack')
    pack = os.path.join(ROOT, 'pack')
    n = 0
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('modrinth.index.json', json.dumps(manifest, indent=1))
        for top in OVERRIDE_DIRS:
            for dirpath, _, names in os.walk(os.path.join(pack, top)):
                for nm in names:
                    if nm.endswith(SKIP):
                        continue
                    full = os.path.join(dirpath, nm)
                    z.write(full, 'overrides/' + os.path.relpath(full, pack).replace(os.sep, '/')); n += 1
        z.write(os.path.join(pack, 'options.txt'), 'overrides/options.txt'); n += 1
        with zipfile.ZipFile(bundle_zip) as b:
            for nm in b.namelist():
                z.writestr('overrides/' + nm, b.read(nm)); n += 1
    print(f'{path}\n  {len(index["files"])} downloads, {n} override files ({len(index["bundled"])} bundled jars)')


if __name__ == '__main__':
    if sys.argv[1] == 'refresh':
        refresh(sys.argv[2])
    else:
        build(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
