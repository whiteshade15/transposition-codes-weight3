# Produces cert41.json: branch tree, integer clique weights at each leaf (denominator D). Untrusted search.
import itertools,json,sys,highspy,numpy as np,networkx as nx
n,K,W,TARGET=map(int,sys.argv[1:5])
TARGET+=1
D=10**6
V=[c for c in itertools.combinations(range(n),K)];I={v:i for i,v in enumerate(V)}
def nb(v):
    r=[v]
    for a in range(n if W else n-1):
        if (a in v)!=((a+1)%n in v): r.append(tuple(sorted(set(v)^{a,(a+1)%n})))
    return r
G=nx.Graph();G.add_nodes_from(range(len(V)))
for v in V:G.add_edges_from(itertools.combinations([I[x] for x in nb(v)],2))
C=[sorted(c) for c in nx.find_cliques(G)];CV=[[] for _ in V]
for j,c in enumerate(C):
    for i in c:CV[i].append(j)
h=highspy.Highs();h.setOptionValue('output_flag',False)
for i in V:h.addVar(0,1);h.changeColCost(h.getNumCol()-1,-1.0)
for c in C:h.addRow(-highspy.kHighsInf,1.0,len(c),np.array(c,dtype=np.int32),np.ones(len(c)))
def solve(free):
    for i in range(len(V)):h.changeColBounds(i,0,1 if i in free else 0)
    h.run();s=h.getSolution();return -h.getInfo().objective_function_value,s.col_value,s.row_dual
def leaf(free,dual):
    w={j:int(-d*D+.999) for j,d in enumerate(dual) if -d>1e-7}
    for i in free:
        s=sum(w.get(j,0) for j in CV[i])
        if s<D:
            j=CV[i][0];w[j]=w.get(j,0)+D-s
    return w
print("LP",solve(frozenset(range(len(V))))[0],flush=True)
leaves=0
def go(free,k,depth):
    global leaves
    v,x,d=solve(free)
    if k+v<TARGET-1e-3:
        w=leaf(free,d)
        if k*D+sum(w.values())<TARGET*D:
            leaves+=1
            if leaves%200==0:print(leaves,depth,flush=True)
            return {"w":[[list(map(lambda i:''.join('1' if p in V[i] else '0' for p in range(n)),C[j])),a] for j,a in w.items()]}
    fr=[i for i in free if 1e-6<x[i]<1-1e-6]
    assert fr,"integer solution of size 42?"
    # strong branching on best candidates
    fr.sort(key=lambda i:abs(x[i]-.5)); best=None
    for i in fr[:12]:
        a=k+1+solve(free-set(G[i])-{i})[0]; b=k+solve(free-{i})[0]
        s=max(v+k-a,1e-6)*max(v+k-b,1e-6)
        if best is None or s>best[0]:best=(s,i)
    i=best[1]
    return {"v":''.join('1' if p in V[i] else '0' for p in range(n)),"in":go(free-set(G[i])-{i},k+1,depth+1),"out":go(free-{i},k,depth+1)}
t=go(frozenset(range(len(V))),0,0)
json.dump({"n":n,"weight":K,"cyclic":W,"bound":TARGET-1,"D":D,"tree":t},open(f'cert_n{n}_k{K}_{"cyc" if W else "lin"}.json','w'),separators=(',',':'))
print('leaves',leaves)
