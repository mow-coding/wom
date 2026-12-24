# wom

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**Can we change the programming language without changing what a survey answer means?** The first study in wom (pronounced “ohm”) starts with four people and one unanswered question. You can check the reasoning here without installing anything.

The [guide to social capital and networks](references/social-capital/README.en.md) covers 128 works and three correction notices. It also asks what a blank means when the survey allows only one name.

When [two contacts](references/social-capital/studies/theory/README.en.md#f20) send the same vacancy, we have two routes to one opening. See how choices like this change the interpretation of 28 studies.

## Did B and C give the same answer?

Imagine a club with four members. We ask each one, “Which of the other three members did you go to for advice last month?” They can name as many as they like. Each person they name counts once, even if they spoke every day.

| Member | Survey record | People they named | Members who named them | Most who could name them if C replied |
| --- | --- | ---: | ---: | ---: |
| A | B and C | 2 | 0 | 1 |
| B | Explicitly chose “nobody” | 0 | 2 | 3 |
| C | Did not answer | Unknown | 1 | 1 |
| D | B | 1 | 0 | 1 |

B reported asking no other club member for advice. C left the question unanswered. Recording both as zero would invent an answer for C. We do know that A reported asking C for advice.

**How many members named B?** Two in the records we have, A and D. If C replied, the total could be two or three. C cannot name C, so the number of people naming C would stay at one. These limits describe possible survey responses. They tell us little about who is influential or isolated.

## Compare the same rule in four languages

Read the [fictional responses](examples/01-advice/responses.tsv). `NONE` means an explicit “nobody” and `UNKNOWN` means no answer. Compare [Python](examples/01-advice/advice.py), [JavaScript](examples/01-advice/advice.mjs), [Perl](examples/01-advice/advice.pl) and [SQL for SQLite](examples/01-advice/advice.sql).

To run the [comparison](examples/01-advice/check.py) from the repository folder, use Python 3.9+, Node.js 18+ and Perl 5.16+. Python supplies SQLite. No extra packages are needed.

```sh
python examples/01-advice/check.py
```

Try a thought experiment. If C explicitly chose “nobody”, whose numbers would change? C’s unknown becomes zero. B’s maximum falls from three to two. The maxima for A and D both fall from one to zero. The recorded nominations stay the same. Agreement across programs helps us check our translation of the rule. Whether the question captures social support still needs a researcher's judgment.

### Read the network as a matrix

In this **adjacency matrix**, each row is a respondent and each column a possible adviser. The 1 in row A, column B means A named B. A 0 means the respondent did not name that person. A ? means the answer is unknown and – rules out choosing oneself.

| ↓ → | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| A | – | 1 | 1 | 0 |
| B | 0 | – | 0 | 0 |
| C | ? | ? | – | ? |
| D | 0 | 1 | 0 | – |

Drawing only the reported arrows leaves both B and C with no outgoing arrows. Keep the response status separately. The [NetworkX comparison](examples/01-advice/compare_networkx.py) draws all eight possible answers by C to check the lower and upper bounds.

## Where this is going

A sociology student who studied social networks in depth started wom. The long-term question is how researchers and AI can express a claim so others can check its assumptions and evidence. For now we compare research decisions across languages. We have yet to design a language or settle its syntax.

[The second case compares Simmel’s third party and betweenness centrality](examples/02-third-party/README.en.md). A person can be reported to have tried to mediate a dispute even when their score is zero. See why the same network can support different reports.

**Contribute a case.** [Open an issue](https://github.com/mow-coding/wom/issues/new) in your preferred language with a fictional example, two plausible readings and what would change your mind. No code required. Keep real participant records and identifying details private. [Research log and AI roles](RESEARCH.md#en) · [Contributor guide](CONTRIBUTING.md#en)

## Reuse

Original code, embedded code examples and fictional data use [Apache-2.0](LICENSE). Original prose and translations use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). For prose, credit [wom contributors](https://github.com/mow-coding/wom), link the license and indicate any changes. Third-party materials keep their own terms. [Scope and attribution](LICENSING.md#en)
