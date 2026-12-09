# A Counterexample to the Kraus–Dehmer–Schutte Conjecture on Minimum Sphere-Based Graph Entropy

A connected graph of order 15 has strictly smaller exponentially weighted sphere entropy than every tree of order 15. This disproves Conjecture 5.1 of Kraus, Dehmer and Schutte (2013), for the decay parameter k = 1 suggested in their definition of the exponential sequence.

## Original conjecture

V. Kraus, M. Dehmer and M. Schutte, *On Sphere-Regular Graphs and the Extremality of Information-Theoretic Network Measures*, MATCH Communications in Mathematical and in Computer Chemistry **70** (2013), 885–900, Conjecture 5.1, p. 895.

> The minimal graph for $I_{f_S}$ with the exponential sequence is a tree.

The conjecture further predicts a generalized star. It is also recorded in X. Li and M. Wei, *A survey of recent results in (generalized) graph entropies*, arXiv:1505.04658 (2015).

- [Original paper (PDF)](https://match.pmf.kg.ac.rs/electronic_versions/Match70/n3/match70n3_885-900.pdf)
- [Li–Wei survey](https://arxiv.org/abs/1505.04658)

## Counterexample

Take a complete graph on vertices 0 through 8, and attach the path 8–9–10–11–12–13–14 to vertex 8. The resulting lollipop graph has 15 vertices, 42 edges and diameter 7.

For the sphere functional with exponential decay parameter k = 1, the normalized weight and entropy are

$$f(v)=\sum_{u\ne v}e^{-(d(u,v)-1)},\qquad p(v)=\frac{f(v)}{\sum_w f(w)}.$$

$$H(G)=-\sum_v p(v)\log p(v).$$

Natural logarithms are used; a different logarithm base greater than one leaves all comparisons unchanged.

| Graph class | Entropy (nats, rounded) |
|---|---:|
| Lollipop graph | 2.607873220381334 |
| Minimum over all 15-vertex trees | 2.612431294764602 |
| Difference | 0.004558074383267 |

The unique minimizing tree, up to isomorphism, is a subdivided seven-leaf star (seven branches of length two).

## Certified comparison

The verification enumerates all 7,741 non-isomorphic trees of order 15 using NetworkX. Every entropy is enclosed in an outward-rounded Decimal interval. In particular, the following deliberately widened decimal bounds hold:

| Quantity | Lower bound | Upper bound |
|---|---:|---:|
| Lollipop entropy | 2.60787322038133 | 2.60787322038134 |
| Minimum tree entropy | 2.61243129476460 | 2.61243129476461 |

The upper bound for the lollipop is strictly smaller than the lower bound for every tree. Consequently no tree can attain the global minimum among connected graphs of this order. This is sufficient to refute the conjecture; identifying the global minimizer is unnecessary.

See [PROOF.md](PROOF.md) for the derivation, interval method and precise computational scope. The actual output is in [results.txt](results.txt).

## Reproduction

Requires Python 3.11+ and NetworkX 3.6.1.

```bash
python -m pip install -r requirements.txt
python verify.py
```

The script checks the tree count, strict separation of all entropy intervals from the counterexample interval, and uniqueness of the minimizing tree. Explicit edge lists are in [graphs.json](graphs.json).

## Scope

This is a finite computational disproof, conditional only on the correctness of the exhaustive generator, shortest-path calculations and interval implementation. It does not establish the smallest possible counterexample, the global minimizer at order 15, or publication priority. No DOI for the original article is asserted.

## License

[MIT](LICENSE).
