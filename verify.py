#!/usr/bin/env python3
"""Certified entropy comparisons using outward-rounded Decimal intervals."""
from collections import Counter
from decimal import Context, Decimal, ROUND_FLOOR, ROUND_CEILING, ROUND_HALF_EVEN
from functools import lru_cache
import networkx as nx

PREC = 40
LO = Context(prec=PREC, rounding=ROUND_FLOOR)
HI = Context(prec=PREC, rounding=ROUND_CEILING)
NEAR = Context(prec=PREC, rounding=ROUND_HALF_EVEN)
D = Decimal

def point(x):
    x = D(x)
    return x, x

def add(a,b):
    return LO.add(a[0],b[0]), HI.add(a[1],b[1])

def sub(a,b):
    return LO.subtract(a[0],b[1]), HI.subtract(a[1],b[0])

def mul(a,b):
    pairs = [(x,y) for x in a for y in b]
    return min(LO.multiply(x,y) for x,y in pairs), max(HI.multiply(x,y) for x,y in pairs)

def div(a,b):
    assert b[0] > 0
    pairs = [(x,y) for x in a for y in b]
    return min(LO.divide(x,y) for x,y in pairs), max(HI.divide(x,y) for x,y in pairs)

def log(a):
    assert a[0] > 0
    # Decimal ln and exp are correctly rounded to nearest; one adjacent
    # representable number in each direction encloses the exact result.
    return NEAR.next_minus(NEAR.ln(a[0])), NEAR.next_plus(NEAR.ln(a[1]))

def exp_point(x):
    y = NEAR.exp(D(x))
    return NEAR.next_minus(y), NEAR.next_plus(y)

def total(xs):
    t = point(0)
    for x in xs:
        t = add(t,x)
    return t

WEIGHTS = [point(1)] + [exp_point(-j) for j in range(1,14)]

@lru_cache(maxsize=None)
def terms(profile):
    f = total(mul(point(c),w) for c,w in zip(profile,WEIGHTS) if c)
    return f, mul(f,log(f))

def profiles(g):
    assert len(g) == 15 and nx.is_connected(g)
    out = Counter()
    for _,dist in nx.all_pairs_shortest_path_length(g):
        counts = Counter(dist.values())
        out[tuple(counts[i] for i in range(1,15))] += 1
    return out

def entropy(g):
    ps = profiles(g)
    fs, flogs = [], []
    for p,m in ps.items():
        f,flog = terms(p)
        fs.append(mul(point(m),f))
        flogs.append(mul(point(m),flog))
    F = total(fs)
    return sub(log(F),div(total(flogs),F))

def show(label, interval):
    print(f'{label}: [{interval[0]}, {interval[1]}]')

def main():
    g = nx.lollipop_graph(9,6)
    assert len(g)==15 and g.number_of_edges()==42 and nx.diameter(g)==7
    candidate = entropy(g)
    # Collect intervals and the corresponding graph6 encodings.
    records = []
    for tree in nx.nonisomorphic_trees(15):
        assert nx.is_tree(tree) and len(tree)==15
        records.append((entropy(tree), nx.to_graph6_bytes(tree,header=False).decode().strip()))
    assert len(records)==7741
    min_lower = min(h[0] for h,_ in records)
    min_upper = min(h[1] for h,_ in records)
    best, best_g6 = min(records,key=lambda r:r[0][1])
    others = [h[0] for h,g6 in records if g6!=best_g6]
    assert len(others)==7740
    assert candidate[1] < min_lower
    assert best[1] < min(others)
    best_tree = nx.from_graph6_bytes(best_g6.encode())
    star = nx.Graph((0,i) for i in range(1,8))
    star.add_edges_from((i,i+7) for i in range(1,8))
    assert nx.is_isomorphic(best_tree,star)
    print(f'NetworkX {nx.__version__}; Decimal precision {PREC}')
    print(f'Trees checked: {len(records)}')
    show('Lollipop entropy',candidate)
    show('Minimum tree entropy',(min_lower,min_upper))
    show('Gap (tree minimum minus lollipop)',sub((min_lower,min_upper),candidate))
    print('Minimum tree graph6:',best_g6)
    print('Unique minimizing tree: seven length-two branches')
    print('All strict interval comparisons passed.')

if __name__=='__main__':
    main()
