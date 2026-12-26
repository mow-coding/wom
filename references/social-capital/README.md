# 사회연결망의 측정과 추론

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

이 자료는 연결망에서 관찰한 관계가 어떤 조건에서 사회적 자원이나 중개 기회, 집단 간 접촉의 지표가 될 수 있는지 다룬다. 논문에 명시된 주장과 예제를 위해 추가한 가정을 구분한다.

[문헌 128건과 정정 공지 3건](CATALOGUE.md) · [서지관리 프로그램용 RIS](references.ris) · [wom 처음으로](../../README.md)

## [논문의 주장과 실행 가능한 반례](studies/claims/README.md)

[유대의 강도·제약·동원 가능한 자원·동류성](studies/core/README.md)에서는 네 저작의 핵심 명제를 비교한다. 같은 집단의 친구가 절반을 차지해도, 접촉 가능한 사람 중 같은 집단의 비율이 25%인지 75%인지에 따라 기준과의 차이는 +25%포인트 또는 −25%포인트가 된다.

[판본과 검토 범위](studies/review-05.tsv) · [판본별 검토와 AI 기여](studies/claims/README.md#coverage)

광범위한 문헌 목록과 별도로 핵심 28건을 선정했다. Claude는 05판의 19건에서 원문 또는 다른 판본과 대조했다. 9건은 원문 대조 전이며 추가 사례 11건 중 4건도 판정을 보류했다. 06판 검토에서는 27편의 원문 또는 다른 판본을 확인했다. 07판에서는 [논증 120개](studies/arguments/README.md)를 규칙과 사례에 연결했다. 07판의 검토 범위와 담당은 [연구 기록](../../RESEARCH.md#ko)에 있다.

검산은 두 구현이 내놓은 값의 일치와 문헌 판독의 정확성을 구분한다. 5편에서 두 작업의 판독 기록이 있는 7개 항목을 별도 대조한다. 두 구현에 같은 오류를 넣는 시험 3건도 함께 제공한다.

[TSV](studies/calculations/source-values.tsv) · [Python](studies/calculations/check.py) · [JavaScript](studies/core/rules.mjs) · [SQLite](studies/core/homophily.sql)

```sh
python -B references/social-capital/studies/core/check.py
python -B references/social-capital/studies/calculations/test_mutations.py
```

입력 유형과 정밀도를 비교하기 위해 R08을 Rust로 구현했다. Rust 2021과 링커가 있으면 선택 검사를 실행할 수 있다.

[Rust](studies/ports/homophily.rs) · [R08](studies/core/README.md#r08) · [JSON](studies/core/cases.json)

```sh
python -B references/social-capital/studies/ports/check.py
```

F02의 두 명제와 R08의 비교식은 AnTT로도 증명했다. 이웃한 강한 유대가 있는 강한 유대는 다리가 될 수 없고, 셋째 유대까지 강하면 강한 유대의 묶음은 파벌이 된다. 셋째 유대가 약하면 그렇지 않은 네 사람의 반례도 있다. 증명은 전제에서 결론이 따라 나온다는 것만 보인다. 사람들이 실제로 그렇게 하는지, 문헌을 바르게 옮겼는지는 보이지 않는다.

AnTT는 Anthropic이 2026년 12월 연구용으로 공개한 언어 [Rattle](https://github.com/anthropics/rattle)에 딸린 증명 검사기다. 커밋 `3237c14`를 Linux에서 빌드해 검사했다. 배포된 실행 파일이 없어 직접 빌드해야 하므로 선택 검사로 둔다.

[Bridge](studies/ports/granovetter/src/Bridge.antt) · [Clique](studies/ports/granovetter/src/Clique.antt) · [Homophily](studies/ports/granovetter/src/Homophily.antt)

```sh
python -B references/social-capital/studies/ports/proofs.py path/to/rattle/antt
```

R08은 Rattle로도 썼다. Rattle 컴파일러 전체를 만들지 않고 AnTT만으로 컴파일했다. 이 방법은 실행 파일만 만들며 함수의 계약을 증명하지 않는다. 약 17분이 걸리고 메모리를 4GB쯤 쓴다.

[Rattle](studies/ports/homophily.rt)

```sh
python -B references/social-capital/studies/ports/rattle.py path/to/rattle
```

## 분석 단위와 근거

일자리를 알려 줄 수 있는 지인이 여럿이어도 같은 공고를 전해 줬을 수 있다. 반대로 명단 길이가 그대로여도 이름은 전부 바뀔 수 있다. 이 구분을 놓치지 않도록 사람, 관계, 자원, 관찰 시점을 따로 세었다.

[관계와 자원](studies/theory/README.md) · [중개·이동·건강](studies/applied/README.md) · [지명 방향과 명단 변화](studies/bridges/README.md) · [정정과 수치 대조](studies/corrections/README.md) · [같은 결과를 만드는 다른 과정](studies/comparisons/README.md)

앞의 두 묶음에서 저작 14편씩을 읽을 수 있다. 각 글의 식별자(예를 들면 F20)로 아래 계산 결과를 찾는다. 계산은 표의 수치나 가상의 사례가 가정에 맞는지 확인한다. 원자료를 다시 분석하지 않았다.

표와 본문이 다르면 두 값을 남겼다. 친구 관계와 행복에 관한 [초록](CATALOGUE.md#r31)의 58%는 [정정문](CATALOGUE.md#x03)에 따르면 연구 변수 전체의 설명력이다.

[핵심 계산을 실행하는 코드](studies/calculations/check.py)

```sh
python -B references/social-capital/studies/calculations/check.py
python -B references/social-capital/studies/bridges/check.py
python -B references/social-capital/studies/corrections/check.py
python -B references/social-capital/studies/comparisons/check.py
```

## 질문으로 찾아보기

| 연구 질문 | 함께 읽을 자료 |
| --- | --- |
| 취업할 때 도움을 청할 수 있는 사람과 실제로 도와준 사람은 어떻게 다를까? | [자원, 중개와 순환 논증](concepts.md#ko) |
| ‘강한 관계 중 도움을 준 비율’과 ‘도움을 준 관계 중 강한 비율’은 왜 다를까? | [분모, 친구 선택과 관계의 변화](measurement.md#ko) |
| 세 사람의 소속, 지명 방향, 표본 수를 어떻게 확인할까? | [같은 관계를 다르게 읽는 네 가지 사례](readings.md#ko) |
| 설문지가 한 명만 적게 했다면 다른 관계는 어떻게 기록할까? | [질문 수, 지명 상한과 결측](questions.md#ko) · [조언 설문](../../examples/01-advice/README.md) |
| 이사한 사람 수를 비교할 때 서울의 두 순위표를 행별로 빼도 될까? | [도시, 역할과 건강의 분석 단위](context.md#ko) |
| 한 사람이 힘이 되면서 부담도 될 수 있을까? | [면담, 관계망 지도와 맥락](interpretation.md#ko) |
| 누구에게 먼저 권했는지가 마을 전체의 행동을 바꿨을까? | [현장실험, 파급효과와 정정 공지](trials.md#ko) |

## 같은 친구 명단을 두 집단에 놓아 보기

[Chetty 외 I](CATALOGUE.md#n37)의 그림 2a는 기준선 아래 사람들의 친구 중 기준선 위인 비율을 두 배로 환산해 지역 간 경제적 연결성을 비교한다. [II](CATALOGUE.md#n38)는 집단에서 누구를 만날 기회가 있는지와 그 안에서 누구와 친구가 되는지를 구분한다.

가상 사례에서 기준선은 **전체 모집단**의 사회경제적 지위 중앙값으로 고정한다. 기준선 아래인 나를 포함해 모임은 20명이다. 내 친구 네 명은 모두 이 모임에 있다. 이 중 기준선 위인 비율을 `p`, 모임 전체에서 그 비율을 `e`라 하자.

| 모임 | 친구 중 기준선 위 | 전체 중 기준선 위 | 2p | 친구 형성 편향 1 − p/e |
| --- | ---: | ---: | ---: | ---: |
| 가 | 1/4 | 5/20 | 0.5 | 0 |
| 나 | 1/4 | 10/20 | 0.5 | 0.5 |

나에서는 친구 중 해당 비율이 모임 전체 비율의 절반이다. 이 차이만으로 개인의 선호나 차별 의도를 알 수 없다. `2p`도 한 사람의 예시 값이다. 논문의 지역 추정치를 재현하려면 대상 인구와 집계 방법까지 맞춰야 한다.

[Python](exposure.py)과 [SQL](exposure.sql)로 여섯 경우를 대조한다. 해당 친구가 한 명도 없으면 `p = 0`일 수 있다. 친구 자체가 없으면 분모가 0이므로 `p`는 미정이다. `e = 0`이면 편향을 계산할 수 없다. 계산할 수 없는 값은 `null`로 남긴다.

## 친구끼리 닮으면 한 사람이 다른 사람을 바꾼 걸까?

[장기 관찰 연구](CATALOGUE.md#n01)에서 출발해 [키를 대상으로 한 반례 연구의 표 3](CATALOGUE.md#n02)을 보자. 친구의 현재 키에 붙은 계수는 2열 0.18에서 본인의 이전 키를 포함한 3열 0.01로 달라진다. 표의 어느 열인지도 주장에 포함해야 한다.

[Shalizi와 Thomas](CATALOGUE.md#n03)는 관측하지 못한 특성이 친구 선택과 행동에 모두 작용하면 지명 방향에 따른 회귀계수 차이만으로 영향의 크기를 알아낼 수 없음을 보인다. [Aral 외](CATALOGUE.md#n09)는 관찰된 조건이 비슷한 사람을 짝지어 비교하고 그 방법으로도 남는 요인을 논한다. [VanderWeele](CATALOGUE.md#n04)는 숨은 요인이 얼마나 강해야 결론이 달라지는지 따진다. 그 강도가 실제로 그럴듯한지는 별도 판단이다.

**직접 만든 반례**에서 초대장 한 장이 두 친구에게 함께 도착할 확률은 절반이다. A는 첫날, B는 둘째 날 참석할 수 있다. 평소 A는 초대장이 오면 참석하고 오지 않으면 불참한다.

| B가 따르는 규칙 | 평소 관찰되는 (A, B) | A만 불참하게 했을 때 B 참석률 | A만 참석하게 했을 때 B 참석률 |
| --- | --- | ---: | ---: |
| 초대장이 왔는가 | (0,0) 또는 (1,1), 반반 | 50% | 50% |
| A가 참석했는가 | (0,0) 또는 (1,1), 반반 | 0% | 100% |

초대장을 그대로 두고 A의 출석만 바꿀 때 두 설명이 갈린다. [Python](twins.py)과 [JavaScript](twins.mjs)는 이 가정의 계산을 대조한다. 예시는 공통 원인 하나를 다룬다. 동류성의 일반 정리를 증명하거나 실제 효과를 추정하지 않는다.

## 고전에서 후속 연구로

- [Granovetter](CATALOGUE.md#f02)의 약한 관계를 [인맥 추천과 이직 실험](CATALOGUE.md#n05)과 비교해 보자. 무작위로 달라진 것은 플랫폼의 연결 추천이다. 공통 지인 수와 교류 강도 중 무엇으로 측정하느냐에 따라 일자리 이동과의 관계도 달랐다.
- [동류성 종설](CATALOGUE.md#r08)에 이어 [흡연](CATALOGUE.md#n31)과 [성적](CATALOGUE.md#n33) 연구에서 어느 시기에 친구를 선택했고 언제 행동이 변했는지 보자. [친구·조언·취업 선호 모형](CATALOGUE.md#n36)에서는 사람과 사람, 사람과 기업을 연결하는 관계가 다르다.
- [짐멜의 제3자](CATALOGUE.md#f01)와 [가상 세 사람](../../examples/02-third-party/README.md)을 본 뒤 [Cornwell의 측정 절](CATALOGUE.md#n42)을 읽어 보자. 두 지인이 서로 모른다는 것만으로 내가 유일한 중개자라고 할 수 있을까?

## 확인한 범위와 다시 검사하는 법

이번 목록은 질문을 따라 고른 문헌이다. 보건·의학 색인에서 찾은 연구 비중이 크고, 모든 학술지와 언어를 망라하는 체계적 문헌고찰은 아니다. 수록 자체가 결론에 동의한다는 뜻은 없다. [출처별 확인 위치](CATALOGUE.md)는 각 항목 끝에 있다.

| 표시 | 확인 범위 | 저작 수 |
| --- | --- | ---: |
| `body` | 표시한 본문 일부를 대조함 | 65 |
| `tables` | 표와 그림을 대조함 | 1 |
| `abstract` | 해석을 초록 내용으로 한정함 | 56 |
| `record` | 서지만 확인함. 결과의 근거로 쓰지 않음 | 6 |

[이론 F](foundations.tsv) · [관계 R](relationships.tsv) · [맥락 C](contexts.tsv) · [확장 연구 N](inference.tsv) · [별도 정정 공지 X](notices.tsv). 논문과 책·장을 포함한다. RIS에는 공지까지 131건이 들어 있다. 개별 참고문헌의 제목과 저자는 인용한 자료의 표기를 따른다. [이용 조건](../../LICENSING.md#ko)은 외부 자료의 권리까지 부여하지 않는다.

저장소 첫 폴더에서 Python 3.9 이상과 Node.js 18 이상으로 실행한다. 첫 명령은 서지 중복과 생성 파일을 검사한다. 나머지는 두 가상 사례를 각각 독립적으로 계산한다.

```sh
python references/social-capital/build.py --check
python references/social-capital/exposure.py
python references/social-capital/twins.py
```

서지 수정 후에는 [생성기](build.py)를 `--check` 없이 실행한다. 이 검사는 논문의 결론이나 외부 링크의 현재 접속 가능성을 판정하지 않는다.

연구자가 주제와 범위를 정했다. OpenAI Codex의 주 세션과 보조 세션 3개가 모두 `gpt-6.3-astra`(추론 수준 `ultra`)를 사용해 문헌 선정, 근거 대조, 사례 설계, 구현, 번역과 자체 검사를 분담했다. 05 최초 공개 시점에는 Claude와 외부 연구자의 독립 검토가 완료되지 않았다. [연구 기록과 AI 설정](../../RESEARCH.md#ko)

05판 공개 후 Anthropic Claude Code가 원문과 구현을 대조했다. `claude-fable-5-2`는 `max`로 초기 검토를 맡았고 `medium`은 작업 중단과 진행 상황 정리에만 썼다. `claude-opus-5-6`는 `high`로 추가 대조와 반례 검사를 거쳐 최종 판정을 내렸다. [05판 원문 대조 범위](../../RESEARCH.md#ko-05)

- [06판 검토와 07판 구현](../../RESEARCH.md#ko-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [07판 독립 검토](../../RESEARCH.md#ko-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
