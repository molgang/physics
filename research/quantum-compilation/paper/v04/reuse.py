"""Plan exploratory reruns by task, never replace official release checks."""
from pathlib import Path
import hashlib,json,zipfile,sys
def hashes(path):
    out={}
    with zipfile.ZipFile(path) as z:
        if len(set(z.namelist()))!=len(z.namelist()):raise ValueError('duplicate file')
        for name in z.namelist():
            with z.open(name) as f:out[name]=hashlib.file_digest(f,'sha256').hexdigest()
    return out
def plan(parent,candidate,context_same=False,release=False):
    groups={'I':{'invsqrt.kmb'},'D':{'dqi.kmb'},
            'C':{'dfthcsos/submission.npz'}|{f'dfthcsos/angle_k_{i}.kmb' for i in range(15)}}
    if set(parent)!=set(candidate) or set(candidate)!=set.union(*groups.values()):raise ValueError('unexpected file list')
    changed={k for k in parent if parent[k]!=candidate[k]}
    return {'changed':sorted(changed),'run':[k for k,files in groups.items() if release or not context_same or files&changed]}
if __name__=='__main__':
    a,b=map(hashes,sys.argv[1:3])
    print(json.dumps({'exploratory_if_all_settings_match':plan(a,b,True),'unknown_settings':plan(a,b),'release':plan(a,b,True,True)},indent=2))
