# Mathematical argument and computational certificate

## 1. Definitions and target

Let $G=(V,E)$ be a connected simple undirected graph on $n\ge2$ vertices. Let $S_i(v)$ be the set of vertices at distance $i$ from $v$. Equations (4), (5) and (6c) of the original paper define a Shannon entropy obtained from the sphere functional with weights $c_i=S e^{-(i-1)k}$, where $S>0$. The authors identify $k=1$ as an intuitive parameter choice. We take this value throughout. Since the factor $S$ cancels when the vertex weights are normalized, we may set

$$f(v)=\sum_{i=1}^{n-1}|S_i(v)|e^{-(i-1)},\quad F=\sum_{v\in V} f(v).$$

Every $f(v)>0$. The entropy in nats is

$$H(G)=-\sum_v\frac{f(v)}F\log\left(\frac{f(v)}F\right)=\log F-\frac{\sum_v f(v)\log f(v)}F.$$

Conjecture 5.1 (p. 895) asserts that a minimizing graph for the exponential sphere sequence is a tree and further predicts a generalized star. A single connected graph with entropy strictly smaller than every tree of the same order disproves the tree assertion for $k=1$.

## 2. Explicit graph

Let $G$ be the clique on vertices $0,\ldots,8$ together with the six edges $(8,9),(9,10),\ldots,(13,14)$. This is connected and simple, has order 15 and size 42. It is not a tree because it contains a clique of order nine. Its diameter is seven.

Writing $q=e^{-1}$, the weights for the eight clique vertices other than 8 are all

$$8+\sum_{j=1}^{6}q^j.$$

For the attachment vertex 8 the weight is

$$8+\sum_{j=0}^{5}q^j.$$

For the path vertex $8+t$, with $1\le t\le6$, the weight is

$$\sum_{j=0}^{t-1}q^j+\sum_{j=0}^{5-t}q^j+8q^t,$$

where an empty sum is zero. The first term counts path vertices toward the attachment, including vertex 8; the second counts those farther away; the third counts the eight remaining clique vertices.

For comparison, the minimizing tree found by enumeration is the subdivided star with seven branches of length two. Its central, intermediate and leaf weights are respectively

$$7+7q,\quad 2+6q+6q^2,\quad 1+q+6q^2+6q^3.$$

The three types occur with multiplicities 1, 7 and 7. The formulas give an independent way to compute the two displayed entropies without constructing adjacency matrices. They alone do not certify optimality among trees.

## 3. Exhaustive enumeration

The program `verify.py` uses `networkx.nonisomorphic_trees(15)` to generate one representative of each unlabeled tree on 15 vertices. This generator implements the Wright–Richmond–Odlyzko–McKay enumeration algorithm. The number of representatives is 7,741, consistent with [OEIS A000055](https://oeis.org/A000055). The program verifies the count and that each output is a tree of the required order. Completeness relies on the established enumeration algorithm and its implementation, not just on the count.

For every graph, unweighted shortest-path lengths are calculated by NetworkX. Counts of each positive distance give the integer sphere-size profile of each vertex. The weights depend only on these profiles, so identical profiles are cached and counted with multiplicity. The entropy is invariant under relabeling, and therefore testing one representative of every tree is sufficient.

## 4. Interval arithmetic

Every real quantity is represented by a pair of finite decimal endpoints enclosing its value. Decimal precision is 40 significant digits. Addition, subtraction, multiplication and division use explicit contexts rounding toward negative and positive infinity, respectively. Multiplication and division consider all endpoint pairs; denominators are strictly positive. This handles signed intermediate quantities correctly.

Python's Decimal `exp` and `ln` are correctly rounded to nearest (ROUND_HALF_EVEN). For the exponential at an exact integer, the result is widened to the adjacent representable values on both sides. For the logarithm of an interval, monotonicity permits computing the lower and upper endpoint logarithms separately, then widening each outward by one representable value. These operations are valid enclosures for the finite normal values used here. The exact value 1 is used for the weight at distance 1.

The resulting enclosures propagate through the entropy formula in Section 1. In particular, the verifier compares the actual Decimal endpoints, not rounded display values. For each tree $T$, it verifies the strict inequality through the minimum lower endpoint among all trees. The minimum of a finite collection of interval-enclosed quantities lies between the minimum lower endpoint and minimum upper endpoint of those intervals.

The output of the verification run, conservatively widened for display, is

$$2.60787322038133\le H(G)\le 2.60787322038134,$$

$$2.61243129476460\le\min_{T\in\mathcal T_{15}} H(T)\le2.61243129476461.$$

The full 40-digit endpoints are in `results.txt`. The unique minimizing tree is independently identified up to isomorphism by strict separation of its upper endpoint from all other tree lower endpoints.

## 5. Conclusion

The strict gap proves that $H(G)<H(T)$ for every tree $T$ on 15 vertices. Since there are finitely many connected simple graphs of this order, the global minimum exists and cannot be attained by a tree. Thus Conjecture 5.1 fails for the exponential sequence at $k=1$. QED (computer-assisted).

The argument uses a finite exhaustive computation and correctly rounded arithmetic rather than a symbolic characterization of all minimizing graphs. No claim is made that this is the smallest counterexample, that the lollipop is globally minimizing, or that this is the first public disproof.

## References

1. V. Kraus, M. Dehmer, M. Schutte, *On Sphere-Regular Graphs and the Extremality of Information-Theoretic Network Measures*, MATCH Commun. Math. Comput. Chem. **70** (2013), 885–900. [PDF](https://match.pmf.kg.ac.rs/electronic_versions/Match70/n3/match70n3_885-900.pdf).
2. X. Li, M. Wei, *A survey of recent results in (generalized) graph entropies*, arXiv:1505.04658 (2015). [Survey](https://arxiv.org/abs/1505.04658).
3. R. A. Wright, B. Richmond, A. Odlyzko, B. D. McKay, *Constant time generation of free trees*, SIAM Journal on Computing **15** (1986), 540–548.
4. [NetworkX nonisomorphic_trees documentation](https://networkx.org/documentation/stable/reference/generated/networkx.generators.nonisomorphic_trees.nonisomorphic_trees.html).
5. [Python Decimal documentation](https://docs.python.org/3/library/decimal.html).
