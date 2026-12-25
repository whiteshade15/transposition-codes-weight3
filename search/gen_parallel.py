import sys,re
src=open('gen.py').read().split('t=go(')[0].replace('fr[:12]','fr[:10]')
src=re.sub(r'print\("LP".*\n','',src); exec(src)
import multiprocessing as mp,time
DEP=7
def go2(free,k,d,path,jobs):
    if d==DEP: jobs.append((free,k)); return ("J",len(jobs)-1)
    v,x,du=solve(free)
    if k+v<TARGET-1e-3: return go(free,k,d)
    fr=[i for i in free if 1e-6<x[i]<1-1e-6]; assert fr
    fr.sort(key=lambda i:abs(x[i]-.5));best=None
    for i in fr[:40]:
        a=k+1+solve(free-set(G[i])-{i})[0]; b=k+solve(free-{i})[0]
        s=max(v+k-a,1e-6)*max(v+k-b,1e-6)
        if best is None or s>best[0]:best=(s,i)
    i=best[1]
    return {"v":''.join('1' if p in V[i] else '0' for p in range(n)),"in":go2(free-set(G[i])-{i},k+1,d+1,path,jobs),"out":go2(free-{i},k,d+1,path,jobs)}
def work(a):
    global leaves
    leaves=0; import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()): r=go(a[1][0],a[1][1],0)
    return a[0],r,leaves
def fill(t,R):
    if isinstance(t,tuple):return R[t[1]]
    if "v" in t:t["in"]=fill(t["in"],R);t["out"]=fill(t["out"],R)
    return t
jobs=[];t=go2(frozenset(range(len(V))),0,0,'',jobs);print('jobs',len(jobs),flush=True)
R={};tot=0;t0=time.time()
with mp.Pool(4) as p:
    for i,r,l in p.imap_unordered(work,enumerate(jobs)):
        R[i]=r;tot+=l;print(len(R),'/',len(jobs),'leaves',tot,round(time.time()-t0),flush=True)
json.dump({"n":n,"weight":K,"cyclic":W,"bound":TARGET-1,"D":D,"tree":fill(t,R)},open(f'cert_n{n}_k{K}_{"cyc" if W else "lin"}.json','w'),separators=(',',':'))
print('done')
