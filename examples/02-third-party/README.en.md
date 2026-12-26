# Reported attempts to mediate and betweenness centrality

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

A, B and C all know one another. In this three-person network, C’s betweenness centrality is zero. When a dispute arose between A and B, C reportedly tried to help them reach an agreement on their own. Whether they reached an agreement is unknown.

This is a constructed example. We test one proposed rule for interpreting a number. We have no observations about the prevalence or success of mediation.

## What Simmel wrote

In [Simmel’s 1902 article, part II](https://doi.org/10.1086/211128), a third party may strengthen an existing relationship (pp. 166–167). A nonpartisan may facilitate agreement while leaving the decision to the parties (pp. 167–169, 172–173). Even the way someone listens can matter (p. 170). A third party empowered to decide occupies a different role, though actual cases can blur this distinction.

The journal confirms the bibliographic details. We read the passages in the [Brock University transcription](https://brocku.ca/MeadProject/Simmel/Simmel_1902b.html) and did not collate it with an original page scan. These passages give no shortest-path formula. **The proposed equivalence below is ours.**

## A position and a report

We deliberately keep two records separate.

1. **Before the dispute.** For the preceding 30 days, a line means two people knew each other. All three pairs are observed. Lines are undirected and have length one. This is a closed network of three people.
2. **During the dispute.** A separate report says C tried to help A and B reach their own agreement (`yes`), explicitly says C did not (`no`), or leaves the matter unresolved (`unknown`). Reports can be wrong. A missing report stays unknown.

C’s score is the fraction of shortest paths from A to B that pass through C. We exclude endpoints, use the unnormalized score and assign zero to a disconnected pair. In a three-person network, A and B form the only pair left when C is excluded as an endpoint.

| Prior ties | Report about C | C’s score | Does “positive score if and only if yes” hold? |
| --- | --- | ---: | --- |
| AB, AC, BC | Yes | 0 | No. A positive score is unnecessary. |
| AC, BC | No | 1 | No. A positive score is insufficient. |
| AB, AC, BC | No | 0 | Yes, for this case. |
| AC, BC | Unknown | 1 | Cannot decide. |

**Why the distinction matters.** The first and third rows have identical networks. Any rule that sees only that network must return the same answer for both. It cannot always recover opposite reports. This conclusion depends on allowing both reports for one network. It says nothing about how well a score predicts behavior in a particular population.

Restrict the comparison to C knowing both parties and exclude unknown reports. Two networks remain, with AB present or absent. Allow both yes and no on each. There are 2 × 2 = 4 ways to assign a fixed binary answer to the two networks. We checked every one. Each misses two of the four cases. The conclusion still depends on allowing both reports for each network.

## What changes when the lines have lengths?

Hold the triangle and report fixed. Set AC and BC to one unit each. If AB costs one, two or three units to traverse, C’s score becomes 0, ½ or 1. At two, both paths tie. These are hypothetical costs. Treating friendship strength as distance would require a separate justification.

## Reproduce the check

Run this from the repository root with Python, Node.js and NetworkX. Python supplies SQLite.

```sh
python examples/02-third-party/check.py
```

[Python](triad.py), [JavaScript](triad.mjs) and [SQL](triad.sql) agree on 8 networks × 3 reports. [NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.centrality.betweenness_centrality.html) supplies the reference paths and scores. Our [runner](check.py) assigns the reference verdicts. Each implementation gives 8 agreements, 8 counterexamples and 8 unresolved cases. Even always predicting “no” gives the same counts by design. These are not estimates of accuracy. Seven additional distance checks cover four distinct weighted networks.

**Next empirical question.** Among people with the same network position, who was asked to mediate, who tried, and who had authority to decide? Those are three different observations.

[Sources, edition checks and AI contributions](SOURCES.md#en) · [Back to wom](../../README.en.md)

[Implementation and review](../../RESEARCH.md#en-02) · OpenAI Codex · `gpt-6.3-astra` · `ultra` · the lead and five supporting sessions
