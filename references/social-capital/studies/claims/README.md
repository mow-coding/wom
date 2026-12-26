# 논문의 주장과 실행 가능한 반례

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← 사회연결망의 측정과 추론](../../README.md) · [서지](../../CATALOGUE.md) · [TSV](index.tsv)

논문에서 어떤 전제가 결론에 필요한지 드러내기 위해 한 번에 하나의 조건을 바꾸거나, 같은 관찰을 만들어 내는 다른 과정을 구성한다. 각 저작에서 선택한 논증의 일부를 실행할 수 있다. 전체 이론의 형식화와 원자료 분석은 별도 과제다.

| 사례와 한계 | ID | 입력과 예상값 |
|---|---|---|
| [고전의 명제](../core/README.md) | [F02](../../CATALOGUE.md#f02) · [F08](../../CATALOGUE.md#f08) · [F20](../../CATALOGUE.md#f20) · [R08](../../CATALOGUE.md#r08) | [JSON](../core/cases.json) · [Python](../core/rules.py) · [JavaScript](../core/rules.mjs) |
| [자원, 지지와 관계의 변화](theory/README.md) | [F06](../../CATALOGUE.md#f06) · [R05](../../CATALOGUE.md#r05) · [F10](../../CATALOGUE.md#f10) · [F11](../../CATALOGUE.md#f11) · [F12](../../CATALOGUE.md#f12) · [F17](../../CATALOGUE.md#f17) · [R13](../../CATALOGUE.md#r13) · [R07](../../CATALOGUE.md#r07) · [R22](../../CATALOGUE.md#r22) · [R03](../../CATALOGUE.md#r03) | [JSON](theory/cases.json) · [Python](theory/rules.py) · [JavaScript](theory/rules.mjs) |
| [중개, 이동과 연결망 측정](networks/README.md) | [F15](../../CATALOGUE.md#f15) · [C01](../../CATALOGUE.md#c01) · [C02](../../CATALOGUE.md#c02) · [C04](../../CATALOGUE.md#c04) · [C05](../../CATALOGUE.md#c05) · [C06](../../CATALOGUE.md#c06) · [C07](../../CATALOGUE.md#c07) | [JSON](networks/cases.json) · [Python](networks/rules.py) · [JavaScript](networks/rules.mjs) |
| [지역과 건강](health/README.md) | [C09](../../CATALOGUE.md#c09) · [C23](../../CATALOGUE.md#c23) · [C10](../../CATALOGUE.md#c10) · [C12](../../CATALOGUE.md#c12) · [C16](../../CATALOGUE.md#c16) · [C15](../../CATALOGUE.md#c15) · [C11](../../CATALOGUE.md#c11) | [JSON](health/cases.json) · [Python](health/rules.py) · [JavaScript](health/rules.mjs) |

## 한 사례를 해석하는 법

R13에서 응답자가 한 행동을 하는 친구를 처음에는 1명, 다음에는 0명으로 보고한다. 친구가 바뀌었을 수도 있고, 같은 친구의 행동이 바뀌었을 수도 있고, 응답자의 보고만 달라졌을 수도 있다. 세 입력 모두 같은 관측값을 낸다. 친구의 신원을 연결하면 교체는 구분할 수 있다. 행동과 인식의 변화까지 구분하려면 다른 관측이 필요하다.

[R13](theory/README.md) · [Python](theory/rules.py) · [JavaScript](theory/rules.mjs) · [JSON](theory/cases.json)

합성 입력을 사용한다. 각 묶음의 설명에서 원전 위치와 가정을 확인한 뒤 같은 폴더의 입력·예상값과 Python 및 JavaScript 함수를 대조할 수 있다. 이전의 수치 검산은 따로 유지한다.

```sh
python -B references/social-capital/studies/claims/check.py
```

[Python + Node.js](check.py) · [SQLite](../core/homophily.sql) · [Rust · R08](../ports/check.py) · [NetworkX](../core/networkx_check.py) · [05 · Python + JavaScript](../calculations/check.py)

<a name="coverage"></a>

## 05판의 원문 대조 범위

핵심 28건 중 19건에서 원문과 대조했다. 9건은 대조 전이다. 아래 수준은 검토자가 확인한 범위를 나타낸다. 표는 05판 검토 당시의 상태다.

**A / B / C / D / E / F** · 해당 판본 전체 / 관련 부분 / 다른 판본 또는 제한된 부분 / 초록 / 서지·재인용 / 미확인

05판 공개 후 Anthropic Claude Code가 원문과 구현을 대조했다. `claude-fable-5-2`는 `max`로 초기 검토를 맡았고 `medium`은 작업 중단과 진행 상황 정리에만 썼다. `claude-opus-5-6`는 `high`로 추가 대조와 반례 검사를 거쳐 최종 판정을 내렸다.

핵심 28편 중 최초 대조를 맡은 편수는 Fable 7편, Opus 12편이다. Opus는 앞선 7편의 지적을 재확인하고 추가 사례 11건 중 3건도 대조했다. [판본별 기여 기록](../../../../RESEARCH.md#ko-05)

[05 · TSV](../review-05.tsv) · [05 · c83327f](https://github.com/MOW-Basoon/wom-research/tree/c83327f9821a6bbaa1b7ba86896f985e209d8e30)

| 05 | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| 28 | 13 | 2 | 4 | 6 | 2 | 1 |
| +11 | 0 | 3 | 0 | 2 | 6 | 0 |

**D–F · 28** · F12 R03 C01 C02 C05 C07 C09 C15 C11

**D–F · +11** · R23 R24 R31/X03 R15 R32 F04 R28 R30

## 06판 검토와 07판 구현

06판은 28편을 검토 대상으로 삼았다. 23편은 표시한 판본 전체를, 4편은 다른 판본이나 일부를 확인했고, C09는 원문을 확인하지 못했다. 이 검토에서 나온 지적에 따라 07판은 논증 120개를 [규칙과 사례](../arguments/README.md)에 연결했다.

| 판 | 담당 | 도구 · 모델 · 추론 수준 |
|---|---|---|
| 06 | 구현 | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 06 | 검토 | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | 규칙, 사례, 검사, 해설, 번역, 자체 검사 | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | 독립 검토 | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 07 | 검토 반영 | Anthropic Claude Code · `claude-opus-5-6` · `high` |

같은 Claude가 이전 판을 검토하고 이번 판을 구현했다. 07판의 검토 범위와 담당은 [연구 기록](../../../../RESEARCH.md#ko)에 있다.

세 번째 검토 뒤 Opus가 수정하고 R08의 Rattle 구현을 추가했다. 공개판 `03535d7`에서 Codex 주 세션과 보조 세션 1개가 일부 계산과 문서, R08의 Rust 호환 코드를 점검했다. 이때 Rattle을 다시 컴파일하거나 원문 전체를 재검토하지 않았다. [판본별 기여 기록](../../../../RESEARCH.md#ko-07)
