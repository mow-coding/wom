# 사회적 관계와 건강

**한국어** · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

혼자 산다는 사실로 사회적 고립을 판정할 수 있을까? 동거인, 의논 상대, 도움을 청할 수 있는 사람은 서로 다른 질문으로 측정한다. 이 자료는 각 연구에서 어떤 사람을 세고, 응답이 없을 때 어떤 판단을 유보하는지 비교한다.

[연구별 질문과 규칙](STUDIES.md) · [서지 34건](works.tsv) · [인용 대조](citation-map.tsv) · [08](../../RESEARCH.md#ko-08)

34건 중 32건은 본문 또는 해당 지면을 확인했다. H17은 초록만으로 결론을 도출할 때의 반례를 제시한다. H32는 서지만 기록했다. H28·H29·H32에는 별도의 인용 행 집계가 없다. 연구 결과를 재현하려면 원자료와 추정 절차가 추가로 필요하다.

## [H29](STUDIES.md#h29) · 쉼에 관한 응답이 빠졌을 때

H29는 충분히 쉬었다는 보고와 쉼을 방해받았다는 보고, 역량 문항 두 개의 응답 번호를 받는다. 역량 문항에는 1부터 5까지의 번호를 쓴다. 0은 미응답이다.

```python
from runpy import run_path

h29 = run_path("references/health-networks/portable/spec.py")["h29"]
assert h29(1, 0, 0, 3) == 1
assert h29(0, 1, 0, 3) == 0
assert h29(1, 0, 6, 3) == 99
```

첫째는 충분히 쉬었다는 보고로 분류된다. 둘째는 필요한 응답이 없어 판단을 유보한다. 셋째는 범위를 벗어나므로 분류 전에 거부한다. 침해 여부 자체가 미상일 때는 원자료 진단기가 결측을 반환하지만, 논문의 분류 순서에 따르면 첫째처럼 충분히 쉬었다는 보고만으로도 분류할 수 있다.

[`printed`](contrasts/trends/contrasts.py) · [`diagnose`](portable/validation.py)

## [H20](STUDIES.md#h20) · 모형 간 계수의 변화

사별 전 1년 이내의 계수는 모형 1에서 0.334, 모형 2에서 −0.040이다. 저자는 변화가 유의하다고 보고했다. 두 모형에서 별표가 달라지는 것만으로는 이 결론을 내릴 수 없다. 인쇄된 식으로 40개 비교를 계산하면 32개는 반올림 범위를 고려해도 제곱근 안이 음수다. 여성의 사별 전 3–7년 구간에는 본문의 제외 표현과 괄호 속 유의확률이 엇갈린다.

[H20-tests.tsv](contrasts/limits/H20-tests.tsv) · [check.py](contrasts/limits/check.py)

## 같은 입력으로 검사하기

저장소 최상위에서 Python 3.10 이상과 Node.js 18 이상으로 실행한다. 기본 검사는 Python·JavaScript·SQLite를 실행하고, 별도 도구를 쓰는 일부 검사는 저장된 결과를 대조한다.

```sh
python -B references/health-networks/check.py
python -B references/health-networks/contrasts/limits/check.py --study H20
```

## 프로그램과 검증 범위

- [Python, JavaScript, SQL, R, Julia, Rust, C#, Java](portable/) · 33건에서 하나씩 고른 규칙을 여덟 언어에 옮겼다. 언어별 1,171건 중 281건의 기대값을 직접 정했다. 원식이 같으므로 여러 언어에서 같은 답이 나와도 원문 해석의 타당성이 보장되지는 않는다. [281](portable/examples.txt) · [check.py](portable/check.py) · [run.json](portable/run.json)
- [Python, JavaScript](rules/coverage.tsv) · Python과 JavaScript로 별도 작성한 규칙 87개와 공통 사례 573건이다. 각 규칙을 만들 때 사용한 근거와 이후에 확인한 판본을 구분한다. 후속 검사에는 논문별 모형과 원응답의 경계 사례도 들어 있다. [573](rules/examples.jsonl) · [H01–H34](STUDIES.md)
- [Rattle](ports/) · [Lean](proofs/) · Rattle은 저장된 실행 기록을 대조한다. 선택 검사로 Rust 호환 부분을 실행할 수 있다. Lean의 정리는 명시된 정의와 가정 아래에서만 성립한다. `python -B references/health-networks/check.py --rust`

### 추가 실행에 필요한 도구

아래 명령은 이 폴더에서 실행한다. 꺾쇠괄호 부분은 이미 준비한 도구의 실제 경로로 바꾼다. 각 행을 따로 실행할 수 있다.

| 검사 명령 | 확인한 환경 |
|---|---|
| `python -B portable/check.py --julia <julia>` | Julia 1.10.14 실행 파일 |
| `python -B portable/check.py --webr <npm-project>` | webR 0.6.1이 설치된 npm 프로젝트 폴더와 Node.js 24 |
| `python -B portable/check.py --native` | Windows에서 Rust stable과 .NET Framework 4의 C# 컴파일러 |
| `python -B portable/check.py --java` | 검사 코드에 지정된 JDK 21 이미지가 로컬에 있는 Docker |
| `python -B proofs/check.py --lean <lean>` | Lean 4.8.0 실행 파일. 정리 26개, 계산 사례 566개와 오류를 넣은 변형 5개를 검사한다. |
| `python -B ports/check.py --stage0 <rattle> --program main.rt` | Linux에서 지정 리비전의 소스와 빌드된 AnTT가 필요하다. 이 명령은 148개 사례를 컴파일해 실행하며 계약을 증명하지 않는다. |

[Lean](proofs/run.json) · [Rattle](ports/run.json) · [stage0](ports/check.py) `--unproved`

## 인용 위치와 저작 식별

인쇄 목록 1,545행에서 같은 연구 안의 중복 두 쌍을 합치면 1,543항목이다. 사용 맥락을 확정하지 못한 137행에는 잠정 후보 9행이 포함된다. 번호는 각 목록 안의 위치를 식별한다. DOI가 비어 있거나 사용 메모가 없더라도 인용하지 않았다고 단정할 수 없다.

H01-001은 H01의 목록에서 첫 항목이다. DOI나 PMID가 있는 행은 653개다. 중복을 합친 뒤에도 서로 다른 연구에서 같은 문헌이 다시 등장할 수 있다.

[citation-map.tsv](citation-map.tsv) · [citation-counts.tsv](citation-counts.tsv)

## [wom · 08](../../RESEARCH.md#ko-08)

- 구현·번역·자체 검사 · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- 공개 전 독립 검토 세 차례 · Anthropic Claude Code · `claude-opus-5-6` · `high`

세 번째 검토 뒤 저자의 검정 결과와 반례를 보완했다. 공개용 구성과 번역은 자체 검사를 거쳤다. 사람의 학술 검토나 번역 감수는 아직 없다.
