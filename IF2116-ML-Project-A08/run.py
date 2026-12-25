import nbformat as n, time,json,hashlib
from pathlib import Path
p=Path('notebooks/A08_M1_M7_v2.ipynb')
b=n.read(p,4)
start=time.time()
from ipykernel.inprocess.manager import InProcessKernelManager
from IPython.utils.capture import capture_output
import os,datetime
km=InProcessKernelManager()
km.start_kernel()
shell=km.kernel.shell
shell.run_line_magic("matplotlib","inline")
os.chdir(p.parent)
def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()
for i,cell in enumerate(b.cells):
    if cell.cell_type!='code':continue
    print(i,flush=True)
    cell.metadata.execution={'start':stamp()}
    cell.outputs=[]
    with capture_output() as cap:
        result=shell.run_cell(cell.source,store_history=True)
    result.raise_error()
    cell.execution_count=result.execution_count
    cell.metadata.execution['end']=stamp()
    for key in ['stdout','stderr']:
        s=getattr(cap,key)
        if s:
            if key=='stderr':print(s,flush=True)
            cell.outputs.append(n.v4.new_output('stream',name=key,text=s))
    for o in cap.outputs:
        cell.outputs.append(n.v4.new_output('display_data',data=o.data,metadata=o.metadata))
    print(cell.execution_count,len(cell.outputs),flush=True)
os.chdir('..')
n.validate(b)
cs=[c for c in b.cells if c.cell_type=='code']
outs=[o for c in cs for o in c.outputs]
assert [c.execution_count for c in cs]==list(range(1,len(cs)+1))
assert all(c.outputs for c in cs)
assert not any(o.output_type=='error' or o.get('name')=='stderr' for o in outs)
imgs=[o for o in outs if 'image/png' in o.get('data',{})]
assert len(imgs)==5
n.write(b,p)
a=dict(kernel='ipykernel InProcessKernelManager, fresh process',cells=len(b.cells),code=len(cs),errors=0,stderr=0,images=len(imgs),html=sum('text/html' in o.get('data',{}) for o in outs),seconds=time.time()-start,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),execution=[dict(count=c.execution_count,outputs=len(c.outputs),timestamps=c.metadata.execution) for c in cs])
Path('Audit_A08_v2.json').write_text(json.dumps(a,indent=2))
print(str(a)[:220])
