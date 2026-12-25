from pathlib import Path
import hashlib, csv, sys
root=Path(__file__).resolve().parent
manifest=root/'MANIFEST_SHA256.csv'
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
if sys.argv[1:]==['--refresh']:
    with manifest.open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f)
        w.writerow(['path','sha256'])
        for p in sorted(root.rglob('*')):
            rel=p.relative_to(root)
            if p==manifest or not p.is_file() or p.is_symlink() or set(rel.parts)&{'.venv','.git','__pycache__','.ipynb_checkpoints','.env'}:continue
            w.writerow([rel.as_posix(),digest(p)])
with manifest.open(encoding='utf8') as f:
    rows=list(csv.DictReader(f))
failed=[r['path'] for r in rows if not (root/r['path']).is_file() or digest(root/r['path'])!=r['sha256']]
if failed:sys.exit('Berkas berubah atau hilang: '+str(failed))
print(len(rows),'berkas sesuai manifest.')
