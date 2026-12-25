# checks explicit codes: argv files with one word per line
import sys
from itertools import combinations
for f in sys.argv[1:]:
    C=open(f).read().split();cyc='_cyc' in f
    def ball(x):
        r={x}|{x[:i]+x[i+1]+x[i]+x[i+2:] for i in range(len(x)-1)}
        if cyc:r.add(x[-1]+x[1:-1]+x[0])
        return r
    B=[ball(x) for x in C]
    assert len(set(C))==len(C) and len({(len(x),x.count('1')) for x in C})==1 and all(not a&b for a,b in combinations(B,2)),f
    print(f,'valid, size',len(C))
