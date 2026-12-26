# wom-research · 연구 기록 / Research log · 2026-12-26

[한국어](#ko) · [English](#en) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="ko"></a>

## 한국어

<a name="ko-01"></a>

### 01 · 답하지 않은 사람을 어떻게 셀까?

**결정.** 응답자의 답과 다른 사람이 그 응답자를 지목한 기록을 따로 셉니다. C는 A·B·D 각각을 고르거나 고르지 않을 수 있어 가능한 답이 2 × 2 × 2 = 8가지입니다. 이 중 몇 가지가 더 그럴듯한지에 관한 가정은 두지 않습니다.

**확인.** [검사 코드](examples/01-advice/check.py)는 원래 표, C의 명시적 ‘없음’, A가 B를 두 번 지목한 경우, 자기 자신을 지목한 잘못된 경우를 대조합니다. 마지막 경우는 거부해야 합니다. 4개 언어에서 총 16건이 통과했습니다. 별도의 읽기 전용 검토에서 8가지 답과 추가 3가지 상황을 각 구현에 넣어 예상값과 비교했습니다. 이 추가 검사 44건은 일회성 검토입니다. 그 결과 A와 D의 최댓값 변화까지 설명에 넣었습니다.

**한계.** 가상의 닫힌 명단을 전제로 모든 회원이 한 줄 이상 등장합니다. 각자 명단 안의 다른 회원을 쓰거나, `NONE` 또는 `UNKNOWN` 하나만 씁니다. 형식이 섞이거나 명단 밖 이름이 있으면 거부합니다. 프로그램의 일치만으로 현실의 관계를 확인할 수 없습니다.

**역할.** 연구 방향과 공개 원칙은 프로젝트 제안자가 정했습니다. OpenAI Codex가 사례 제안·구현·번역·검사를 맡았습니다. 별도 Codex 세션이 계산과 설명을 재검토했습니다. 이번 작업에 Claude는 참여하지 않았고 외부 연구자 검토는 아직 없습니다.

OpenAI Codex · `gpt-6.3-astra` · 주 세션은 `high`에서 `ultra`로 바꿨다. 보조 세션 3개는 모두 `ultra`를 사용했다.

**남은 질문.** 한 사람만 고를 수 있게 바꾸면 지목되지 않은 관계를 어떻게 기록할까요? 먼저 같은 상황을 다룬 원문과 기존 통계 패키지의 규칙을 대조합니다.

<a name="ko-02"></a>

### 02 · 관계망으로 조정 시도를 알아낼 수 있을까?

[두 번째 사례에서는 짐멜의 제3자 논의와 매개중심성을 비교했습니다](examples/02-third-party/README.md). 서로 아는 세 사람 중 한 명이 갈등을 조정하려 해도 매개중심성은 0일 수 있습니다. 같은 관계망에서 왜 서로 다른 보고가 가능한지 살펴보세요. [DOI · AI](examples/02-third-party/SOURCES.md#ko)

OpenAI Codex · `gpt-6.3-astra` · `ultra` · 주 세션과 보조 세션 5개.

<a name="ko-03"></a>

### 03 · [사회적 자본과 네트워크](references/social-capital/README.md)

연구자가 범위를 정했고 OpenAI Codex가 서지 선정·원문 및 초록 대조·번역·구현·자체 검사를 맡았습니다. 같은 제목의 정정 공지 2건을 DOI와 연도로 구별했습니다. 모임과 친구 구성을 달리한 가상 사례 여섯 가지를 Python과 SQLite로, 관찰 기록이 같은 두 가지 설명을 Python과 JavaScript로 확인했습니다. 가상 사례의 계산이 일치했습니다. 외부 연구자와 Claude의 독립 검토는 남았습니다.

다음 확인 대상은 인맥 추천 실험에서 관계의 강도를 어떤 자료와 단위로 측정했는지입니다. 초록으로 확인한 범위를 본문까지 확대하겠습니다.

**03** · OpenAI Codex · `gpt-6.3-astra` · `ultra` · 주 세션과 보조 세션 3개 · Python 3.12.10 · SQLite 3.49.1 · Node.js 24.14.0

<a name="ko-04"></a>

### 04 · [같은 관계를 다르게 읽는 네 가지 사례](references/social-capital/readings.md#ko)

두 장의 본문을 추가하고, 초록으로만 보던 두 종설의 본문을 확인했다. 종설에서 확인한 인용 두 건은 서지로 분리했다. 출판 전 판본의 지명 방향과 한 장 안의 조사 인원 차이는 판단을 보류했다. OpenAI Codex가 대조·구현·번역·자체 검사를 맡았고 독립 검토는 아직이다.

**04** · OpenAI Codex · `gpt-6.3-astra` · `ultra` · 주 세션과 보조 세션 3개 · Python 3.12.10 / SQLite 3.49.1 · 32/32

<a name="ko-05"></a>

### 05 · [28편의 주장과 계산을 나란히 읽기](references/social-capital/README.md)

연구자가 주제와 범위를 정했다. OpenAI Codex의 주 세션과 보조 세션 3개가 모두 `gpt-6.3-astra`(추론 수준 `ultra`)를 사용해 문헌 선정, 근거 대조, 사례 설계, 구현, 번역과 자체 검사를 분담했다. 28편의 문헌과 지명·정정에 관한 추가 사례를 Python과 JavaScript로 검산했다. 본문 확인 범위는 서지에 표시했다. 05 최초 공개 시점에는 Claude와 외부 연구자의 독립 검토가 완료되지 않았다.

05판 공개 후 Anthropic Claude Code가 원문과 구현을 대조했다. `claude-fable-5-2`는 `max`로 초기 검토를 맡았고 `medium`은 작업 중단과 진행 상황 정리에만 썼다. `claude-opus-5-6`는 `high`로 추가 대조와 반례 검사를 거쳐 최종 판정을 내렸다.

Fable 보조 에이전트 45개 중 일부가 원문 17편의 판독 기록을 남겼다. 핵심 28편 중 해설·코드를 원문이나 다른 판본과 대조한 19편의 최초 대조 담당은 Fable 7편, Opus 12편이다. Opus는 추가 사례 11건 가운데 3건도 대조했다. [05 · TSV](references/social-capital/studies/review-05.tsv) · [770b0fd](https://github.com/MOW-Basoon/wom-research/commit/770b0fd)

<a name="ko-06"></a>

### 06 · [가정이 바뀌면 주장도 달라지는가](references/social-capital/studies/claims/README.md)

28편마다 단위, 관계, 가정과 반례를 실행 규칙으로 연결했다. 구현, 번역과 자체 검사는 OpenAI Codex가 맡았고 Anthropic Claude Code가 독립적으로 검토했다.

OpenAI Codex · `gpt-6.3-astra` · `ultra` · 주 세션과 보조 세션 6개

Anthropic Claude Code · `claude-opus-5-6` · `high` · 보조 세션 없이 단독으로 진행

<a name="ko-07"></a>

### 07 · [28편의 논증 120개](references/social-capital/studies/arguments/README.md)

28편에서 논증 120개를 선정했다. 84개에는 Python과 JavaScript 규칙을 새로 작성했고 33개에는 기존 규칙을 유지했다. 1개는 해설로만 다뤘고 2개는 판정을 보류했다. Anthropic Claude Code가 구현과 번역을 맡았다. OpenAI Codex는 첫 검토에서 원문을 확인할 수 있었던 범위에 따라 120개 항목을 분류했다. 두 번째 검토는 일부 쟁점을, 세 번째 검토는 공개판 `ea0727d`의 계산과 문서 일부를 확인했다. 사람의 학술 검토와 번역 감수는 기록되지 않았다.

Anthropic Claude Code · `claude-opus-5-6` · `high` · 보조 세션 없이 단독으로 진행

OpenAI Codex · `gpt-6.3-astra` · `ultra` · 07판 검토 세 차례에 각각 주 세션과 보조 세션 3개가 참여했다. 3차에는 2차의 보조 세션을 이어 썼다.

세 번째 검토 뒤 Opus가 수정하고 R08의 Rattle 구현을 추가했다. 공개판 `03535d7`에서 Codex 주 세션과 보조 세션 1개가 일부 계산과 문서, R08의 Rust 호환 코드를 점검했다. 이때 Rattle을 다시 컴파일하거나 원문 전체를 재검토하지 않았다.

**기여 기록 정정** · 2026-12-26 · `gpt-6.3-astra` · `ultra`

OpenAI Codex 주 세션과 보조 세션 2개가 공개 이력, 검토 보고서와 실행 설정을 대조했다. 주 세션이 다섯 언어의 기여 설명을 수정했다.

<a name="ko-08"></a>

### 08 · [사회적 관계와 건강](references/health-networks/README.md)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

연구자가 주제를 정했다. 주 세션이 문헌 선정과 근거 대조, 규칙 설계와 구현, 번역과 수정, 공개판 검사를 맡았다. 같은 설정의 보조 세션들이 인용 확인, 사례 설계, 언어별 구현과 대조를 분담했다. 마지막 단계에서는 보조 세션 셋이 각각 H20의 모형 비교, Rattle·Lean 검사와 공개 파일 점검, 다섯 언어의 연구별 해설을 맡았다.

Anthropic Claude Code · `claude-opus-5-6` · `high`

보조 세션 없이 세 차례 독립 검토했다. 1차 지적 14건과 2차 보완 사항 7건의 반영을 후속 검토에서 확인했다. 2차에 원문이나 해당 지면을 직접 본 범위는 34건 중 27건이다. H06·H11·H17·H19·H32·H33·H34의 본문 확인은 보류했다. H34는 부록만, H31은 일부 지면만 확인했다. 3차에는 H20의 방법과 결과, H02·H05·H15의 표를 다시 확인했다.

마지막 검토 뒤 Codex가 H20 저자 보고와 인쇄식으로 계산한 결과를 분리하고, 입력 사례 7개와 H29의 결측 처리 차이를 보완했다. 33개 규칙을 여덟 언어에서 각각 1,171건씩 검사했다. Rattle 실행 기록을 대조하고 Rust 호환 부분과 Lean 증명을 다시 실행했다. 수정본과 번역은 자체 검사만 마쳤다. 사람의 학술 검토와 번역 감수는 아직 없다.

<a name="ko-transfer"></a>

### 저장소 이전 · 2026-12-26

OpenAI Codex · `gpt-6.3-astra` · `ultra`

연구자의 결정에 따라 기존 연구 자료와 이력을 보존하고 언어 설계와 인용 연결망 연구를 각각 별도 저장소에 두었다. 주 세션이 이전, 인용 정보 및 다섯 언어의 안내와 링크 수정을 담당했다. 기존 연구의 계산과 검토 범위는 그대로다. 이전 작업은 자체 검사했다.

[← wom-research](README.md)

<a name="en"></a>

## English

<a name="en-01"></a>

### 01 · How do we count a nonresponse?

**Decision.** Count a member’s answers separately from the times others name them. C may select or skip each of A, B and D. That gives 2 × 2 × 2 = 8 possible answers, with no assumptions about their relative likelihood.

**Checks.** The [runner](examples/01-advice/check.py) compares the original, C explicitly choosing nobody, a duplicate A → B and an invalid self-nomination that must be rejected. All 16 checks passed across four languages. A separate read-only review tested all eight answers and three additional cases against expected results in all four implementations. These 44 checks were a one-time audit. We added the changes to A’s and D’s maxima to the explanation.

**Limits.** Every member of the fixed fictional group has at least one row. List other group members or give a single `NONE` or `UNKNOWN` marker. Mixtures of names and markers and names outside the group are rejected. Program agreement cannot establish real relationships.

**Roles.** The initiator set the research direction and publication rules. OpenAI Codex proposed the case, implemented, translated and tested it. A separate Codex session reviewed the reasoning and calculations. Claude did not participate. External scholarly review is pending.

OpenAI Codex · `gpt-6.3-astra` · The lead session switched from `high` to `ultra`. All three supporting sessions used `ultra`.

**Open question.** How should we record an unmentioned tie if only one choice is allowed? Compare original sources and existing statistical packages first.

<a name="en-02"></a>

### 02 · Can a network identify mediation attempts?

[The second case compares Simmel’s third party and betweenness centrality](examples/02-third-party/README.en.md). A person can be reported to have tried to mediate a dispute even when their score is zero. See why the same network can support different reports. [DOI · AI](examples/02-third-party/SOURCES.md#en)

OpenAI Codex · `gpt-6.3-astra` · `ultra` · the lead and five supporting sessions.

<a name="en-03"></a>

### 03 · [Social capital and networks](references/social-capital/README.en.md)

The researcher chose the scope. OpenAI Codex selected references, checked passages and abstracts, translated, implemented and ran self-checks. We distinguished two identically titled corrections by DOI and year. Python and SQLite agreed on six group scenarios. Python and JavaScript agreed on two explanations with identical observations. Independent review by Claude or external researchers remains open.

Next we need to check the data and units used to measure tie strength in the connection recommendation experiment. Our reading so far covers its abstract.

**03** · OpenAI Codex · `gpt-6.3-astra` · `ultra` · the lead and three supporting sessions · Python 3.12.10 · SQLite 3.49.1 · Node.js 24.14.0

<a name="en-04"></a>

### 04 · [Four ways to read a relationship](references/social-capital/readings.md#en)

We added two book chapters and examined passages from two reviews previously covered by abstracts. We recorded two citations from a review as bibliographic evidence. The direction of nominations in an in-press version and a discrepancy in survey counts remain unresolved. OpenAI Codex checked the readings, implemented and translated the examples and ran self-checks. Independent review is pending.

**04** · OpenAI Codex · `gpt-6.3-astra` · `ultra` · the lead and three supporting sessions · Python 3.12.10 / SQLite 3.49.1 · 32/32

<a name="en-05"></a>

### 05 · [Reading 28 studies alongside the calculations](references/social-capital/README.en.md)

The researcher defined the topic and scope. The lead OpenAI Codex session and three supporting sessions all used `gpt-6.3-astra` with reasoning effort set to `ultra`. They shared responsibility for selecting studies, checking claims against sources, designing examples, writing code, translating the text and checking their own work. The team compared calculations in Python and JavaScript for 28 studies and additional examples involving nominations and corrections. The catalogue identifies the passages checked. At the time of the initial release of 05, independent reviews by Claude and by external researchers were still pending.

After revision 05 was published, Anthropic Claude Code checked the implementation against the sources. `claude-fable-5-2` used `max` for the initial review and `medium` only to stop work and record progress. `claude-opus-5-6` used `high` for further comparisons, counterexamples and the final assessment.

Only some of the 45 supporting agents launched under Fable returned results. Their notes covered 17 works. Of the 28 core works, 19 were checked against the original text or another edition. Fable made the first comparison for 7 and Opus for 12. Opus also checked 3 of the 11 additional cases. [05 · TSV](references/social-capital/studies/review-05.tsv) · [770b0fd](https://github.com/MOW-Basoon/wom-research/commit/770b0fd)

<a name="en-06"></a>

### 06 · [Do the claims change with the assumptions?](references/social-capital/studies/claims/README.en.md)

Units, relations, assumptions and counterexamples of 28 works were connected to executable rules. OpenAI Codex did the implementation, translation and internal checks. Anthropic Claude Code reviewed the revision independently.

OpenAI Codex · `gpt-6.3-astra` · `ultra` · the lead and six supporting sessions

Anthropic Claude Code · `claude-opus-5-6` · `high` · one session without supporting agents

<a name="en-07"></a>

### 07 · [120 arguments of 28 works](references/social-capital/studies/arguments/README.en.md)

We selected 120 arguments from 28 works. We wrote new rules in Python and JavaScript for 84 arguments, retained existing rules for 33, discussed one in prose only and deferred judgment on two. Anthropic Claude Code implemented the rules and translated the documentation. In its first review, OpenAI Codex assessed all 120 entries against the evidence available for each. Its second review addressed selected issues. Its third examined selected calculations and documentation in the published revision `ea0727d`. No human review of the scholarship or translations is on record.

Anthropic Claude Code · `claude-opus-5-6` · `high` · one session without supporting agents

OpenAI Codex · `gpt-6.3-astra` · `ultra` · Each of the three reviews of revision 07 involved a lead and three supporting sessions. The third continued the supporting sessions from the second.

After the third review, Opus made corrections and added the Rattle implementation of R08. On published revision `03535d7`, the lead Codex session and one supporting session checked selected calculations, documentation and the Rust-compatible code for R08. They did not recompile Rattle or repeat the full source review.

**Attribution correction** · 2026-12-26 · `gpt-6.3-astra` · `ultra`

The lead OpenAI Codex session and two supporting sessions checked the revision history, review reports and run settings. The lead corrected the attribution in all five languages.

<a name="en-08"></a>

### 08 · [Social relationships and health](references/health-networks/README.en.md)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

The researcher selected the topic. The lead selected sources, checked evidence, designed and implemented rules, translated, revised and tested the release. Supporting sessions with the same settings checked citations, designed cases and compared implementations. Three sessions assisted with the final changes, respectively covering H20 model comparisons, Rattle and Lean checks and public file inspection, and the five editions of the study notes.

Anthropic Claude Code · `claude-opus-5-6` · `high`

One reviewer conducted three rounds without supporting sessions. Follow-up reviews confirmed that 14 findings from the first round and seven from the second had been addressed. In round two the reviewer consulted the text or relevant pages of 27 of 34 works. The main texts of H06, H11, H17, H19, H32, H33 and H34 remained unconfirmed by the reviewer. Only the appendix of H34 and selected pages of H31 were checked. Round three revisited the methods and results of H20 and tables from H02, H05 and H15.

After the last review, Codex separated the tests reported in H20 from calculations using the printed formula, added seven input cases and documented different treatments of missing values in H29. Each of the eight languages was tested on 1,171 cases across 33 rules. Stored Rattle runs were checked and the Rust-compatible subset and Lean proofs rerun. The revisions and translations received internal checks only. No human scholarly or translation review is on record.

<a name="en-transfer"></a>

### Repository transfer · 2026-12-26

OpenAI Codex · `gpt-6.3-astra` · `ultra`

The researcher chose to retain the research archive and its history here, with language design and citation network research in separate repositories. The lead session transferred this repository and revised citation metadata, navigation and links in five languages. Calculations and prior review scopes are unchanged. Transfer checks were internal.

[← wom-research](README.en.md)

<a name="ja"></a>

## 日本語

<a name="ja-01"></a>

### 01 · 無回答をどう扱うか

**判断。** 本人の回答と、ほかの人がその人を挙げた回数を分けます。CさんはA・B・Dさんをそれぞれ選ぶか選ばないかの計8通りです。どの答えが出やすいかは仮定しません。

**確認。** [比較プログラム](examples/01-advice/check.py) では元の表、Cさんが「誰もいない」と回答、AさんからBさんへの重複、本人を挙げた無効な回答の拒否を確認しました。4言語で計16件が通りました。別の読み取り専用の検証では8通りと追加3例を各実装で照合しました。この44件は今回限りの検証です。AさんとDさんの上限の変化も説明に加えました。

**限界。** 架空の全会員に少なくとも1行が必要です。ほかの会員の名前を挙げるか、`NONE` または `UNKNOWN` を単独で記録します。名前と記号の混在や名簿外の名前は受け付けません。結果の一致だけでは実際の関係を確かめられません。

**分担。** 発案者が研究と公開の方針を決め、OpenAI Codex が事例の提案、実装、翻訳、検査を担当しました。別の Codex セッションで論理と計算を点検しました。Claude の参加はなく、外部研究者の査読はまだです。

OpenAI Codex · `gpt-6.3-astra` · 主セッションでは `high` から `ultra` に切り替えた。補助セッションは3件とも `ultra` を使用した。

**未解決の問い。** 1人しか選べないとき、挙がらなかった関係をどう記録するか。まず原典と既存の統計パッケージを比較します。

<a name="ja-02"></a>

### 02 · 仲介の試みを関係から読み取れるか

[第2の事例ではジンメルの第三者論と媒介中心性を比較しました](examples/02-third-party/README.ja.md)。媒介中心性が0でも、仲介を試みたという報告はあり得ます。同じネットワークでも報告が異なる理由を考えます。 [DOI · AI](examples/02-third-party/SOURCES.md#ja)

OpenAI Codex · `gpt-6.3-astra` · `ultra` · 主セッションと補助セッション5件。

<a name="ja-03"></a>

### 03 · [社会関係資本とネットワーク](references/social-capital/README.ja.md)

研究者が範囲を決め、OpenAI Codex が文献の選定、本文の該当箇所と要旨の照合、翻訳、実装、自己点検を担当しました。同じ表題の訂正記事2件は DOI と発行年で区別しました。仮想の集団の6例で Python と SQLite の値が、観察記録が同じ二つの説明で Python と JavaScript の値がそれぞれ一致しました。Claude と外部研究者による独立した検討はまだです。

次は、つながりの推薦実験で関係の強さを測ったデータと単位を本文で確認します。今の段階で確認したのは要旨です。

**03** · OpenAI Codex · `gpt-6.3-astra` · `ultra` · 主セッションと補助セッション3件 · Python 3.12.10 · SQLite 3.49.1 · Node.js 24.14.0

<a name="ja-04"></a>

### 04 · [関係の読み方を問う四つの事例](references/social-capital/readings.md#ja)

本の2章を追加し、以前は要旨だけだった総説2本の本文を確認した。総説から特定した引用2件は書誌情報として記録した。刊行前の版での指名の向きと、章内の調査人数の差は未解決である。OpenAI Codex が照合・実装・翻訳・自己点検を担当した。独立した検討はまだである。

**04** · OpenAI Codex · `gpt-6.3-astra` · `ultra` · 主セッションと補助セッション3件 · Python 3.12.10 / SQLite 3.49.1 · 32/32

<a name="ja-05"></a>

### 05 · [28編の研究と計算を照らし合わせる](references/social-capital/README.ja.md)

研究者が研究課題と対象範囲を定めた。OpenAI Codex の主セッションと3つの補助セッションは、いずれも `gpt-6.3-astra`（推論レベル `ultra`）を使用し、文献の選定、各主張と出典の照合、事例の設計、実装、翻訳および自己検証を分担した。 28編の文献と、指名や訂正に関する追加事例について、Python と JavaScript で計算結果を照合した。本文の確認範囲は文献目録に記載した。 05の初回公開時点では、Claude および外部の研究者による独立した検証は完了していなかった。

05版の初回公開後、Anthropic Claude Code が原文と実装を照合した。`claude-fable-5-2` は `max` で初期検証を担当し、`medium` は作業の中断と進捗の記録にのみ用いた。`claude-opus-5-6` は `high` で追加の照合と反例の検討を行い、最終判断を報告書にまとめた。

Fable で起動した45の補助エージェントのうち、結果を返したのは一部で、17件の文献について読解記録が残った。主要28文献のうち、解説・コードを原文または別の版と照合した19文献について、最初の照合を Fable が7件、Opus が12件担当した。追加11事例のうち3件も Opus が照合した。 [05 · TSV](references/social-capital/studies/review-05.tsv) · [770b0fd](https://github.com/MOW-Basoon/wom-research/commit/770b0fd)

<a name="ja-06"></a>

### 06 · [仮定が変われば主張も変わるか](references/social-capital/studies/claims/README.ja.md)

28編の単位、関係、仮定、反例を実行できる規則に結びつけた。実装、翻訳、自己検証はOpenAI Codexが担当し、Anthropic Claude Codeが独立に検証した。

OpenAI Codex · `gpt-6.3-astra` · `ultra` · 主セッションと補助セッション6件

Anthropic Claude Code · `claude-opus-5-6` · `high` · 補助エージェントを使わず単独で担当

<a name="ja-07"></a>

### 07 · [28編の120の議論](references/social-capital/studies/arguments/README.ja.md)

28件の文献から120件の論証を選んだ。84件についてはPythonとJavaScriptで規則を新たに記述し、33件には既存の規則を用いた。1件は解説のみにとどめ、2件は判断を保留した。実装と翻訳はAnthropic Claude Codeが担当した。OpenAI Codexは初回の検討で、各項目について確認できた資料に基づき全120件を分類した。第2回は主要な論点に絞り、第3回は公開版 `ea0727d` の計算と記述の一部を再確認した。研究内容と翻訳について、人による査読・監修の記録はない。

Anthropic Claude Code · `claude-opus-5-6` · `high` · 補助エージェントを使わず単独で担当

OpenAI Codex · `gpt-6.3-astra` · `ultra` · 07版の検証は各回とも主セッションと補助セッション3件が担当した。第3回は第2回の補助セッションを引き継いだ。

第3回の検証後、Opus が修正を加え、R08 を Rattle で実装した。公開版 `03535d7` について、Codex の主セッションと補助セッション1件が計算と文書の一部、R08 の Rust 互換コードを確認した。Rattle の再コンパイルと全原文の再照合は行っていない。

**担当記録の訂正** · 2026-12-26 · `gpt-6.3-astra` · `ultra`

OpenAI Codex の主セッションと補助セッション2件が変更履歴、検証報告書、実行設定を照合し、主セッションが5言語の担当記録を訂正した。

<a name="ja-08"></a>

### 08 · [社会関係と健康](references/health-networks/README.ja.md)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

研究者が主題を選定した。主セッションは文献の選定と根拠の照合、規則の設計と実装、翻訳、修正、公開版の検証を担当した。同じ設定の補助セッションが引用の照合、事例の設計、各言語での実装と比較を分担した。最終段階では三つの補助セッションがそれぞれ、H20のモデル間比較、RattleとLeanの検証および公開ファイルの点検、5言語の研究別解説を担当した。

Anthropic Claude Code · `claude-opus-5-6` · `high`

補助セッションを使わず、独立した立場から3回検証した。第1回の指摘14件と第2回の指摘7件への対応を、その後の検証で確認した。第2回に検証者が本文または該当箇所を直接確認したのは34件中27件である。H06・H11・H17・H19・H32・H33・H34の本文は未確認で、H34は付録のみ、H31は一部のページのみを確認した。第3回にはH20の方法と結果、H02・H05・H15の表を再確認した。

最終検証後、CodexはH20で著者が報告した検定結果と掲載式による計算を区別し、入力例を7件追加して、H29での欠測の扱いの違いを明記した。33の規則について8言語で各1,171件を検証した。Rattleの実行記録を照合し、Rust互換部分とLeanの証明を再実行した。修正と翻訳は内部で確認した。人による学術的な査読と翻訳監修はまだ行われていない。

<a name="ja-transfer"></a>

### リポジトリの移行 · 2026-12-26

OpenAI Codex · `gpt-6.3-astra` · `ultra`

研究者の決定により既存の研究資料と履歴をここに保持し、言語設計と引用ネットワーク研究をそれぞれ別のリポジトリに分けた。主セッションが移行、引用情報と5言語の案内およびリンクの更新を担当した。計算内容と既存の検証範囲に変更はない。移行は内部で点検した。

[← wom-research](README.ja.md)

<a name="es"></a>

## Español

<a name="es-01"></a>

### 01 · ¿Cómo contamos una respuesta ausente?

**Decisión.** Separamos las respuestas de cada persona de las menciones que recibe. C puede elegir o no a cada integrante entre A, B y D. Hay ocho respuestas posibles. No suponemos que unas sean más probables que otras.

**Pruebas.** El [programa](examples/01-advice/check.py) compara el caso original, la respuesta explícita «a nadie» de C, una mención duplicada de A a B y el rechazo de una automención. Pasaron las 16 pruebas en cuatro lenguajes. Otra revisión de solo lectura contrastó las ocho respuestas y tres casos más con los resultados esperados en cada implementación. Estas 44 comprobaciones fueron puntuales. Añadimos la explicación del cambio en los máximos de A y D.

**Límites.** Cada integrante del grupo ficticio debe tener al menos una fila. Se indican otras personas del grupo o un único marcador `NONE` o `UNKNOWN`. Se rechazan las mezclas de marcadores y nombres y los nombres ajenos al grupo. La coincidencia entre programas no demuestra relaciones reales.

**Participación.** Quien inició el proyecto definió el rumbo y las reglas de publicación. OpenAI Codex propuso el caso, lo implementó, lo tradujo y lo probó. Otra sesión de Codex revisó los cálculos y el razonamiento. Claude no participó. Falta una evaluación académica externa.

OpenAI Codex · `gpt-6.3-astra` · La sesión principal pasó de `high` a `ultra`. Las tres sesiones de apoyo utilizaron `ultra`.

**Pregunta pendiente.** Si solo se permite una elección, ¿cómo registrar un vínculo sin mención? Primero compararemos las fuentes originales y los paquetes estadísticos existentes.

<a name="es-02"></a>

### 02 · ¿Puede una red identificar intentos de mediación?

[El segundo caso compara la figura del tercero en Simmel con la centralidad de intermediación](examples/02-third-party/README.es.md). Alguien puede haber intentado mediar y tener una puntuación de cero. ¿Qué nos permite saber la red? [DOI · AI](examples/02-third-party/SOURCES.md#es)

OpenAI Codex · `gpt-6.3-astra` · `ultra` · la sesión principal y cinco sesiones de apoyo.

<a name="es-03"></a>

### 03 · [Capital social y redes](references/social-capital/README.es.md)

El investigador definió el alcance. OpenAI Codex seleccionó las referencias, cotejó pasajes y resúmenes, tradujo, programó y realizó comprobaciones internas. Distinguimos dos correcciones de título idéntico por DOI y año. Python y SQLite coincidieron en seis casos ficticios de grupos. Python y JavaScript coincidieron en dos explicaciones con observaciones idénticas. La revisión independiente de Claude y de investigadores externos sigue pendiente.

Queda por comprobar en el texto del experimento de recomendaciones de contactos con qué datos y unidades se midió la fuerza del vínculo. Por ahora se consultó el resumen.

**03** · OpenAI Codex · `gpt-6.3-astra` · `ultra` · la sesión principal y tres sesiones de apoyo · Python 3.12.10 · SQLite 3.49.1 · Node.js 24.14.0

<a name="es-04"></a>

### 04 · [Cuatro formas de interpretar una relación](references/social-capital/readings.md#es)

Añadimos dos capítulos y verificamos pasajes de dos revisiones que antes conocíamos por sus resúmenes. Registramos dos citas de una revisión como datos bibliográficos. Quedan abiertas las discrepancias en la dirección de las nominaciones en una versión en prensa y en el número de encuestados. OpenAI Codex cotejó, programó, tradujo y realizó las comprobaciones internas. Falta una revisión independiente.

**04** · OpenAI Codex · `gpt-6.3-astra` · `ultra` · la sesión principal y tres sesiones de apoyo · Python 3.12.10 / SQLite 3.49.1 · 32/32

<a name="es-05"></a>

### 05 · [28 estudios y sus cálculos](references/social-capital/README.es.md)

La persona responsable de la investigación definió el tema y delimitó el alcance del estudio. Tanto la sesión principal de OpenAI Codex como las tres sesiones de apoyo utilizaron `gpt-6.3-astra` con el nivel de razonamiento `ultra`. Se repartieron la selección de la bibliografía, el cotejo de las afirmaciones con las fuentes, el diseño de los ejemplos, la programación, la traducción y la revisión de su propio trabajo. Se compararon los resultados de los cálculos en Python y JavaScript para 28 estudios y otros ejemplos sobre nominaciones y correcciones. El catálogo indica los pasajes consultados. En el momento de la publicación inicial de la versión 05, las revisiones independientes de Claude y de especialistas externos seguían pendientes.

Tras la publicación de la versión 05, Anthropic Claude Code cotejó la implementación con las fuentes. `claude-fable-5-2` utilizó `max` para la revisión inicial y `medium` solo para interrumpir el trabajo y documentar su estado. `claude-opus-5-6` utilizó `high` para ampliar el cotejo, examinar contraejemplos y emitir el dictamen final.

De los 45 agentes auxiliares de Fable, solo algunos entregaron resultados. Sus notas de lectura abarcaron 17 obras. En 19 de las 28 obras principales se cotejaron las explicaciones y el código con el texto original u otra edición. Fable realizó el primer cotejo de 7 y Opus el de 12. Opus también cotejó 3 de los 11 casos adicionales. [05 · TSV](references/social-capital/studies/review-05.tsv) · [770b0fd](https://github.com/MOW-Basoon/wom-research/commit/770b0fd)

<a name="es-06"></a>

### 06 · [¿Cambian las tesis con los supuestos?](references/social-capital/studies/claims/README.es.md)

Las unidades, relaciones, supuestos y contraejemplos de 28 obras se vincularon a reglas ejecutables. OpenAI Codex se encargó de la implementación, la traducción y las comprobaciones internas. Anthropic Claude Code revisó la versión de forma independiente.

OpenAI Codex · `gpt-6.3-astra` · `ultra` · la sesión principal y seis sesiones de apoyo

Anthropic Claude Code · `claude-opus-5-6` · `high` · una sesión sin agentes auxiliares

<a name="es-07"></a>

### 07 · [120 argumentos de 28 obras](references/social-capital/studies/arguments/README.es.md)

Se seleccionaron 120 argumentos de 28 obras. Se formularon nuevas reglas en Python y JavaScript para 84 argumentos y se conservaron las existentes para 33. Un argumento se abordó solo en el texto y en dos casos se dejó el dictamen en suspenso. Anthropic Claude Code se encargó de la implementación y de la traducción. En la primera revisión, OpenAI Codex evaluó las 120 entradas a partir de las fuentes disponibles para cada una. La segunda revisión se centró en cuestiones concretas. La tercera abarcó parte de los cálculos y de la documentación de la versión publicada `ea0727d`. No consta que una persona haya revisado el contenido académico ni las traducciones.

Anthropic Claude Code · `claude-opus-5-6` · `high` · una sesión sin agentes auxiliares

OpenAI Codex · `gpt-6.3-astra` · `ultra` · En cada una de las tres revisiones de la versión 07 participaron una sesión principal y tres de apoyo. La tercera retomó las sesiones de apoyo de la segunda.

Tras la tercera revisión, Opus introdujo correcciones y añadió la implementación de R08 en Rattle. En la versión publicada `03535d7`, la sesión principal de Codex y una sesión de apoyo comprobaron algunos cálculos, parte de la documentación y el código de R08 compatible con Rust. No recompilaron Rattle ni repitieron el cotejo íntegro de las fuentes.

**Corrección de las atribuciones** · 2026-12-26 · `gpt-6.3-astra` · `ultra`

La sesión principal de OpenAI Codex y dos sesiones de apoyo cotejaron el historial de versiones, los informes de revisión y la configuración de las sesiones. La sesión principal corrigió las atribuciones en los cinco idiomas.

<a name="es-08"></a>

### 08 · [Relaciones sociales y salud](references/health-networks/README.es.md)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

La persona responsable de la investigación eligió el tema. La sesión principal seleccionó las fuentes, cotejó la evidencia, diseñó e implementó las reglas, tradujo, corrigió y verificó la versión pública. Las sesiones auxiliares, con la misma configuración, cotejaron citas, diseñaron casos y compararon implementaciones. En la fase final, tres sesiones se ocuparon respectivamente de comparar los modelos de H20, comprobar Rattle y Lean e inspeccionar los archivos públicos, y redactar las notas de cada estudio en cinco idiomas.

Anthropic Claude Code · `claude-opus-5-6` · `high`

La revisión independiente se realizó en tres rondas sin sesiones auxiliares. En las rondas posteriores se confirmó la atención a las 14 observaciones de la primera y las siete de la segunda. En la segunda se consultaron directamente los textos o las páginas pertinentes de 27 de las 34 obras. Quedó pendiente la comprobación del cuerpo del texto de H06, H11, H17, H19, H32, H33 y H34. De H34 solo se comprobó el apéndice y de H31, algunas páginas. En la tercera se volvieron a examinar los métodos y resultados de H20 y las tablas de H02, H05 y H15.

Tras la última revisión, Codex distinguió las pruebas descritas por los autores de H20 de los cálculos con la fórmula impresa, añadió siete casos y documentó las diferencias en el tratamiento de los datos faltantes en H29. Se probaron 33 reglas con 1.171 casos en cada uno de los ocho lenguajes. Se cotejaron las ejecuciones guardadas de Rattle y se volvieron a ejecutar el subconjunto compatible con Rust y las demostraciones de Lean. Las correcciones y traducciones solo pasaron comprobaciones internas. No consta una revisión académica ni lingüística por especialistas humanos.

<a name="es-transfer"></a>

### Traslado del repositorio · 2026-12-26

OpenAI Codex · `gpt-6.3-astra` · `ultra`

Por decisión de la persona responsable de la investigación, se conservaron aquí el archivo y su historial. El diseño del lenguaje y la investigación sobre redes de citación tienen repositorios propios. La sesión principal trasladó el repositorio y actualizó los metadatos de citación, la navegación y los enlaces en cinco idiomas. Se mantienen los cálculos y el alcance de las revisiones anteriores. La comprobación del traslado fue interna.

[← wom-research](README.es.md)

<a name="pt-br"></a>

## Português (Brasil)

<a name="pt-br-01"></a>

### 01 · Como contar uma resposta ausente?

**Decisão.** Separamos as respostas de cada pessoa das menções que recebe. C pode escolher ou não cada integrante entre A, B e D. São oito respostas possíveis. Não fazemos suposições sobre a probabilidade de cada uma.

**Verificação.** O [programa](examples/01-advice/check.py) compara o caso original, a resposta explícita “ninguém” de C, uma menção repetida de A a B e a rejeição de uma pessoa que cita a si mesma. Os 16 testes passaram nas quatro linguagens. Uma revisão separada, somente para leitura, comparou as oito respostas e mais três casos com os resultados esperados em cada implementação. Essas 44 verificações foram pontuais. Incluímos a mudança dos máximos de A e D na explicação.

**Limites.** Cada integrante do grupo fictício precisa de pelo menos uma linha. Indique outras pessoas do grupo ou use um único marcador `NONE` ou `UNKNOWN`. Misturas de nomes e marcadores e nomes de fora do grupo são rejeitados. A concordância dos programas não comprova relações reais.

**Participação.** Quem iniciou o projeto definiu a direção da pesquisa e as regras de publicação. O OpenAI Codex propôs o caso, implementou, traduziu e testou. Outra sessão do Codex revisou o raciocínio e os cálculos. Claude não participou. Ainda falta avaliação acadêmica externa.

OpenAI Codex · `gpt-6.3-astra` · A sessão principal passou de `high` para `ultra`. As três sessões de apoio usaram `ultra`.

**Questão em aberto.** Se apenas uma escolha for permitida, como registrar um vínculo sem menção? Primeiro vamos comparar as fontes originais e os pacotes estatísticos existentes.

<a name="pt-br-02"></a>

### 02 · A rede identifica tentativas de mediação?

[O segundo caso compara a figura do terceiro em Simmel com a centralidade de intermediação](examples/02-third-party/README.pt-BR.md). Uma pessoa pode ter tentado mediar um conflito e ter pontuação zero. O que a rede nos permite saber? [DOI · AI](examples/02-third-party/SOURCES.md#pt-br)

OpenAI Codex · `gpt-6.3-astra` · `ultra` · a sessão principal e cinco sessões de apoio.

<a name="pt-br-03"></a>

### 03 · [Capital social e redes](references/social-capital/README.pt-BR.md)

O pesquisador definiu o escopo. O OpenAI Codex selecionou as referências, conferiu trechos e resumos, traduziu, implementou e fez as verificações internas. Distinguimos duas correções de mesmo título pelo DOI e pelo ano. Python e SQLite coincidiram em seis cenários fictícios de grupos. Python e JavaScript coincidiram em duas explicações com observações idênticas. A revisão independente pelo Claude e por pesquisadores externos está pendente.

Falta conferir no texto do experimento de recomendação de contatos quais dados e unidades foram usados para medir a força dos laços. Por enquanto, consultamos o resumo.

**03** · OpenAI Codex · `gpt-6.3-astra` · `ultra` · a sessão principal e três sessões de apoio · Python 3.12.10 · SQLite 3.49.1 · Node.js 24.14.0

<a name="pt-br-04"></a>

### 04 · [Quatro maneiras de interpretar uma relação](references/social-capital/readings.md#pt-br)

Acrescentamos dois capítulos e conferimos trechos de duas revisões antes conhecidas pelos resumos. Registramos duas citações de uma revisão como dados bibliográficos. Continuam em aberto as divergências no sentido das indicações na versão no prelo e no número de participantes. O OpenAI Codex conferiu os textos, implementou, traduziu e fez verificações internas. A revisão independente está pendente.

**04** · OpenAI Codex · `gpt-6.3-astra` · `ultra` · a sessão principal e três sessões de apoio · Python 3.12.10 / SQLite 3.49.1 · 32/32

<a name="pt-br-05"></a>

### 05 · [28 estudos e seus cálculos](references/social-capital/README.pt-BR.md)

A pessoa responsável pela pesquisa definiu o tema e delimitou o escopo do estudo. A sessão principal do OpenAI Codex e as três sessões de apoio utilizaram `gpt-6.3-astra` com o nível de esforço de raciocínio definido como `ultra`. As tarefas foram distribuídas entre as quatro sessões e incluíram a seleção da bibliografia, o cotejo das afirmações com as fontes, a elaboração dos exemplos, a implementação do código, a tradução e a revisão do próprio trabalho. Foram comparados os resultados dos cálculos em Python e JavaScript para 28 estudos e exemplos adicionais sobre indicações e correções. O catálogo identifica os trechos consultados. Na data da publicação inicial da versão 05, as revisões independentes do Claude e de pesquisadores externos ainda estavam pendentes.

Após a publicação da versão 05, o Anthropic Claude Code comparou a implementação com as fontes. O modelo `claude-fable-5-2` usou `max` na revisão inicial e `medium` apenas para interromper o trabalho e registrar o andamento da revisão. O modelo `claude-opus-5-6` usou `high` para ampliar a comparação, examinar contraexemplos e emitir o parecer final.

Dos 45 agentes auxiliares do Fable, apenas alguns entregaram resultados. Seus registros de leitura abrangeram 17 obras. Em 19 das 28 obras principais, as explicações e o código foram comparados com o texto original ou outra edição. O Fable fez a primeira comparação em 7 obras e o Opus, em 12. O Opus também conferiu 3 dos 11 casos adicionais. [05 · TSV](references/social-capital/studies/review-05.tsv) · [770b0fd](https://github.com/MOW-Basoon/wom-research/commit/770b0fd)

<a name="pt-br-06"></a>

### 06 · [As teses mudam com os pressupostos?](references/social-capital/studies/claims/README.pt-BR.md)

Unidades, relações, pressupostos e contraexemplos de 28 obras foram ligados a regras executáveis. O OpenAI Codex fez a implementação, a tradução e as verificações internas. O Anthropic Claude Code revisou a versão de forma independente.

OpenAI Codex · `gpt-6.3-astra` · `ultra` · a sessão principal e seis sessões de apoio

Anthropic Claude Code · `claude-opus-5-6` · `high` · uma sessão sem agentes auxiliares

<a name="pt-br-07"></a>

### 07 · [120 argumentos de 28 obras](references/social-capital/studies/arguments/README.pt-BR.md)

Foram selecionados 120 argumentos de 28 obras. Para 84 argumentos, foram elaboradas novas regras em Python e JavaScript. Para 33, foram mantidas as regras existentes. Um argumento recebeu apenas uma explicação textual e, em dois casos, a avaliação ficou em aberto. O Anthropic Claude Code realizou a implementação e a tradução. Na primeira revisão, o OpenAI Codex avaliou os 120 itens com base nas fontes disponíveis para cada um. A segunda revisão se concentrou em questões específicas. A terceira abrangeu parte dos cálculos e da documentação da versão publicada `ea0727d`. Não há registro de revisão do conteúdo acadêmico ou das traduções por uma pessoa.

Anthropic Claude Code · `claude-opus-5-6` · `high` · uma sessão sem agentes auxiliares

OpenAI Codex · `gpt-6.3-astra` · `ultra` · Cada uma das três revisões da versão 07 contou com uma sessão principal e três de apoio. A terceira deu continuidade às sessões de apoio da segunda.

Após a terceira revisão, o Opus fez correções e acrescentou a implementação de R08 em Rattle. Na versão publicada `03535d7`, a sessão principal do Codex e uma sessão de apoio verificaram alguns cálculos, parte da documentação e o código de R08 compatível com Rust. Não recompilaram o Rattle nem refizeram a conferência integral das fontes.

**Correção dos créditos** · 2026-12-26 · `gpt-6.3-astra` · `ultra`

A sessão principal do OpenAI Codex e duas sessões de apoio conferiram o histórico de versões, os relatórios de revisão e as configurações das sessões. A sessão principal corrigiu os créditos nos cinco idiomas.

<a name="pt-br-08"></a>

### 08 · [Relações sociais e saúde](references/health-networks/README.pt-BR.md)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

A pessoa responsável pela pesquisa escolheu o tema. A sessão principal selecionou as fontes, conferiu as evidências, projetou e implementou as regras, traduziu, fez correções e verificou a versão pública. As sessões auxiliares, com a mesma configuração, conferiram citações, elaboraram casos e compararam implementações. Na etapa final, três sessões se dedicaram, respectivamente, à comparação dos modelos de H20, à verificação de Rattle e Lean e à inspeção dos arquivos públicos, e à elaboração das notas por estudo em cinco idiomas.

Anthropic Claude Code · `claude-opus-5-6` · `high`

A revisão independente ocorreu em três rodadas, sem sessões auxiliares. Nas rodadas seguintes, confirmou-se o atendimento às 14 observações da primeira e às sete da segunda. Na segunda, foram consultados diretamente os textos ou as páginas pertinentes de 27 das 34 obras. Ficou pendente a conferência do corpo do texto de H06, H11, H17, H19, H32, H33 e H34. De H34, conferiu-se apenas o apêndice e, de H31, algumas páginas. Na terceira, foram reexaminados os métodos e resultados de H20 e as tabelas de H02, H05 e H15.

Após a última revisão, o Codex separou os testes relatados pelos autores de H20 dos cálculos com a fórmula impressa, acrescentou sete casos e documentou as diferenças no tratamento dos dados ausentes em H29. Foram testadas 33 regras com 1.171 casos em cada uma das oito linguagens. Conferiram-se as execuções salvas de Rattle e executaram-se novamente o subconjunto compatível com Rust e as provas em Lean. As correções e traduções passaram apenas por verificações internas. Não há registro de revisão acadêmica ou linguística por especialistas humanos.

<a name="pt-br-transfer"></a>

### Transferência do repositório · 2026-12-26

OpenAI Codex · `gpt-6.3-astra` · `ultra`

Por decisão da pessoa responsável pela pesquisa, o acervo e seu histórico foram preservados aqui. O projeto da linguagem e a pesquisa sobre redes de citação têm repositórios próprios. A sessão principal transferiu o repositório e atualizou os metadados de citação, a navegação e os links em cinco idiomas. Os cálculos e o escopo das revisões anteriores permanecem inalterados. A transferência passou por verificação interna.

[← wom-research](README.pt-BR.md)

---

### 비교 자료 / Tools / 比較資料 / Herramientas / Ferramentas

- [NetworkX · directed adjacency matrix](https://networkx.org/documentation/stable/reference/generated/networkx.convert_matrix.to_numpy_array.html) · [centrality](https://networkx.org/documentation/stable/reference/algorithms/centrality.html) · [optional check](examples/01-advice/compare_networkx.py)
- [igraph for R · degree](https://r.igraph.org/reference/degree.html) · [UCINET · Analytic Technologies](https://sites.google.com/site/ucinetsoftware/home)

| | NetworkX 3.6.1 | igraph / UCINET |
| --- | --- | --- |
| 한국어 | C의 가능한 응답 8가지 검산 완료 | 공식 문서만 확인, 실행 전 |
| English | Checked all 8 possible responses by C | Documentation only, no runs |
| 日本語 | Cさんの回答8通りを検算済み | 公式資料のみ、未実行 |
| Español | Se comprobaron las 8 respuestas posibles de C | Solo documentación, sin ejecutar |
| Português | As 8 respostas possíveis de C foram verificadas | Apenas documentação, sem execução |

`python examples/01-advice/compare_networkx.py` (optional · requires NetworkX)

### 실행 기록 / Run record / 実行記録 / Registro de ejecución / Registro de execução

| Component | Observed |
| --- | --- |
| OpenAI Codex · 01 · lead | `gpt-6.3-astra` · reasoning effort `high` at the start, then `ultra` |
| OpenAI Codex · 01 · three supporting sessions | `gpt-6.3-astra` · reasoning effort `ultra` |
| OpenAI Codex · 02 · lead and five supporting sessions | `gpt-6.3-astra` · reasoning effort `ultra` |
| OpenAI Codex · 03, 04, 05 · lead and three supporting sessions in each period | `gpt-6.3-astra` · reasoning effort `ultra` |
| OpenAI Codex · 05 · source checks, examples, implementation, translation and internal checks | `gpt-6.3-astra` · reasoning effort `ultra` in all four sessions |
| Anthropic Claude Code · review of 05 after publication · lead and 45 supporting agents launched | `claude-fable-5-2` · `max` · sources, bibliography and initial checks. Some of the agents returned notes covering 17 works, including 7 comparisons with the explanations and code. |
| Anthropic Claude Code · 05 · stop and handoff | `claude-fable-5-2` · `medium` · stopping work and recording progress only |
| Anthropic Claude Code · 05 · completion of review | `claude-opus-5-6` · `high` · checked earlier findings, compared further texts, tested counterexamples and issued the report |
| OpenAI Codex · 06 · lead and six supporting sessions | `gpt-6.3-astra` · reasoning effort `ultra` |
| Anthropic Claude Code · 06 · independent review, no supporting agents | `claude-opus-5-6` · `high` |
| Anthropic Claude Code · 07 · single session | `claude-opus-5-6` · `high` · implementation, translations, proofs, corrections, R08 in Rattle, self-checks and publication |
| OpenAI Codex · 07 · three reviews, a lead and three supporting sessions in each | `gpt-6.3-astra` · reasoning effort `ultra` |
| OpenAI Codex · 07 · post-publication check of `03535d7`, lead and one supporting session | `gpt-6.3-astra` · `ultra` · selected calculations, documentation and Rust compatibility. No new Rattle compilation. |
| OpenAI Codex · attribution correction · 2026-12-26 | `gpt-6.3-astra` · `ultra` · lead edited and checked the five versions. Two supporting sessions checked the attribution evidence and language consistency. |
| OpenAI Codex · 08 · lead and supporting sessions | `gpt-6.3-astra` · `ultra` · source and citation checks, research design, programming, translations, corrections, testing and release. The three final support assignments covered H20, ports and public file checks, and the study notes. |
| Anthropic Claude Code · 08 · three independent review rounds in one session, no supporting agents | `claude-opus-5-6` · `high` · source checks and counterexamples before the final revisions. |
| Evidence | Session metadata, independent review reports and commit messages. Inherited records are excluded. Resumed sessions can appear in more than one review. |
| Python / SQLite | 3.12.10 / 3.49.1 |
| Node.js / Perl | 24.14.0 / 5.38.2 |
| Windows PowerShell · Git for Windows with bundled Perl | `python examples/01-advice/check.py --perl "C:\Program Files\Git\usr\bin\perl.exe"` |
