# wom · 공동 연구 규칙 / Working agreement

[한국어](CONTRIBUTING.md#ko) · [English](CONTRIBUTING.md#en) · [日本語](CONTRIBUTING.md#ja) · [Español](CONTRIBUTING.md#es) · [Português (Brasil)](CONTRIBUTING.md#pt-br)

Codex and Claude use this one agreement. Keep the project name lowercase. Explain reasoning and uncertainty in the researcher's language. Read the relevant README, [research record](RESEARCH.md), [license scope](LICENSING.md) and latest task handoff first. For owner sessions, consult `private/next.md` if present locally. Keep its contents private.

### 역할 전환 / Role assignment

- The researcher's latest assignment controls this task. Either tool can implement or review. A new assignment supersedes an old handoff. “역할 교대” swaps the last confirmed pair. Without a known pair, ask only which role is missing. A topic alone starts source mapping and analysis. Never assume another model participated or send material to it without authorization.
- Check the worktree, branch, outstanding changes and existing PR before edits. Preserve other sessions' work. State scope, owner, plan and acceptance test. Coordinate one writer per file. Record changes of plan and what evidence prompted them.
- **Implementer** translates the claim and prepares reproducible examples. **Reviewer** works read-only on an identified revision, derives expectations independently, looks for counterexamples and reports evidence. Keep self-checks distinct from separate review. Reproduce findings before fixing. Human decisions and unresolved differences stay visible.
- At handoff give the topic, target commit, assigned roles, relevant files, commands, results, known limits and next question. Put public evidence in the research record or PR and keep unpublished notes outside Git. Never infer completion or approval.

### 주제 하나를 받았을 때 / One research topic

1. Break the topic into specific claims. Distinguish primary sources, later interpretations, the researcher's own reading and AI proposals. Check exact editions and pages. A citation alone does not establish a derivation.
2. List units, relations, time, direction, boundary, assumptions, missing values, measurement choices and rival readings. Mark which parts can be calculated, proven conditionally, tested empirically or require interpretation.
3. Inspect existing research software and statistical libraries first. Record versions, defaults, licensing and source links. Use synthetic inputs. Compare multiple languages under the same assumptions with a worked example, boundary case and counterexample. Explain mismatches. Never treat majority agreement as proof.
4. Keep each study's explanation, fixtures, implementations and checks together. The current repository hosts comparative research. Defer language grammar, compiler, branding changes and separate repositories until explicitly decided.
5. Keep Korean, English, Japanese, Spanish and Brazilian Portuguese public explanations aligned. Lead with the research question and a readable example. Disclose who proposed, chose, implemented, translated, reviewed and verified the work. Record provider, exact model/version, observed settings, evidence and gaps. Mark unknowns as `not captured`. Distinguish AI review from human review.
6. Before publication verify source rights, all tracked files, author metadata, rendered links, test results and the public diff. Never publish private course records, raw notes, identifiers, correspondence, machine paths, prompts or secrets. Do not publish someone else's work under our license. Use the existing branch/PR where applicable, avoid redundant CI, respect repository protections and verify the delivered revision.
