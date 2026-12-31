"""Observation 3, fixed encoder thresholds with and without equal workloads."""
from bisect import bisect_right
from collections import defaultdict
from itertools import combinations, combinations_with_replacement
for allow in (False,True):
    generate=combinations_with_replacement if allow else combinations
    for name,A,B,expected in [('upper',[8,16],[8,16],(12,12)),('aligned',[6,11],[12,18],(6,9)),('separate',[5,10,14],[9,13,18],(4,4))]:
        cells=defaultdict(list)
        for a,b in generate(range(23),2):
            costs=[sum(range(a+1,a+15-r))+sum(range(b+1,b+r+1)) for r in range(15)]
            cells[bisect_right(A,a),bisect_right(B,b)].append([v-min(costs) for v in costs])
        worst=max(min(max(v) for v in zip(*rows)) for rows in cells.values())
        n=sum(map(len,cells.values()))
        print('ties',allow,'states',n,name,'loss',worst)
        assert n==(253,276)[allow] and worst==expected[allow]
