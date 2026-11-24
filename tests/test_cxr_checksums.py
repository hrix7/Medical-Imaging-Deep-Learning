import hashlib,json
from pathlib import Path
import pytest
from scripts.build_cxr_fixture import build
from src.cxr_manifest import audit

def setup(root):
 build(root)
 files={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in root.glob('*.png')}
 path=root/'checksums.json';path.write_text(json.dumps({'algorithm':'sha256','files':files},sort_keys=True))
 return path,files

def test_exact_inventory_and_tampered_image_are_distinguished(tmp_path):
 path,files=setup(tmp_path)
 def run():return audit(tmp_path/'manifest.csv',tmp_path/'source.json',tmp_path,checksums=path)
 r=run();assert r['passed'];assert r==run()
 assert r['provenance']['checksum_inventory_sha256']==hashlib.sha256(path.read_bytes()).hexdigest()
 # Lossless re-encoding changes file bytes while retaining supported image pixels.
 from PIL import Image,PngImagePlugin
 image=tmp_path/'fixture-0.png'
 with Image.open(image) as im:
  info=PngImagePlugin.PngInfo();info.add_text('fixture','changed encoding');im.save(image,pnginfo=info)
 r=run();assert not r['passed'];assert {'code':'release_checksum_mismatch','rows':[2]} in r['issues']
 assert 'fixture-0.png' not in json.dumps(r)

@pytest.mark.parametrize('change',['missing','extra','malformed','algorithm','duplicate'])
def test_incomplete_or_ambiguous_inventory_fails_closed(tmp_path,change):
 path,files=setup(tmp_path)
 if change=='missing':files.pop(next(iter(files)))
 if change=='extra':files['unlisted.png']='0'*64
 if change=='malformed':files[next(iter(files))]='not-a-hash'
 value={'algorithm':'md5' if change=='algorithm' else 'sha256','files':files}
 path.write_text(json.dumps(value))
 if change=='duplicate':path.write_text('{"algorithm":"sha256","algorithm":"sha256","files":{}}')
 with pytest.raises(ValueError):audit(tmp_path/'manifest.csv',tmp_path/'source.json',tmp_path,checksums=path)

def test_optional_inventory_is_not_silently_claimed_verified(tmp_path):
 setup(tmp_path);r=audit(tmp_path/'manifest.csv',tmp_path/'source.json',tmp_path)
 assert r['passed'];assert r['provenance']['checksum_inventory_sha256'] is None
 assert r['training_readiness']=='not_assessed'

def test_cli_checksum_inventory_enforces_failure_exit(tmp_path):
 import subprocess,sys
 path,files=setup(tmp_path)
 cmd=[sys.executable,'-m','src.cxr_manifest',str(tmp_path/'manifest.csv'),'--source',str(tmp_path/'source.json'),'--data-root',str(tmp_path),'--checksums',str(path)]
 assert subprocess.run(cmd,capture_output=True).returncode==0
 files['fixture-0.png']='0'*64;path.write_text(json.dumps({'algorithm':'sha256','files':files}))
 result=subprocess.run(cmd,capture_output=True,text=True)
 assert result.returncode==1;assert not json.loads(result.stdout)['passed'];assert not result.stderr
