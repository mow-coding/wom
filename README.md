# wom-research

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom-research는 사회과학 문헌의 주장을 가정과 관찰 단위별로 나누고, 같은 연구 규칙을 여러 프로그래밍 언어로 구현해 비교하는 공개 연구 저장소다.

[wom](https://github.com/MOW-Basoon/wom) · 언어 설계  |  [Black Box et al.](https://github.com/MOW-Basoon/black-box-et-al) · 인용 관계와 의미 유사도

## 연구 자료

- [사회적 관계와 건강](references/health-networks/README.md) · [문헌 34건과 검증 사례](references/health-networks/STUDIES.md) · [08](RESEARCH.md#ko-08)
- [사회연결망의 측정과 추론](references/social-capital/README.md)
- [논문의 주장과 실행 가능한 반례](references/social-capital/studies/claims/README.md)
- [28편에서 고른 논증 120개](references/social-capital/studies/arguments/README.md)
- [유대의 강도, 제약, 동원 가능한 자원, 동류성](references/social-capital/studies/core/README.md)
- [설문 무응답과 명시적 비지명](examples/01-advice/README.md)
- [제3자의 조정 시도와 매개중심성](examples/02-third-party/README.md)
- [문헌 128건과 정정 3건](references/social-capital/CATALOGUE.md) · [RIS](references/social-capital/references.ris)

## 사례 실행

Python 3.10 이상과 Node.js 18 이상이 필요합니다. 저장소 최상위에서 아래 명령을 실행하면 가상 입력에 대한 예상값과 각 구현의 출력을 대조합니다.

```sh
python -B references/social-capital/studies/claims/check.py
```

28편에서 선택한 논증을 Python과 JavaScript로 비교합니다. 같은 관찰을 만드는 다른 설명과 반례도 포함합니다. 동류성 사례에는 SQLite 구현과 선택적으로 실행할 수 있는 Rust 구현이 있습니다.

## 검증과 기여

[검토 범위와 AI 기여](RESEARCH.md#ko) · [기여 절차](CONTRIBUTING.md#ko) · [인용 정보](CITATION.cff) · [이용 조건](LICENSING.md#ko)

프로젝트의 주요 작업과 AI 검토는 판본마다 담당이 달랐다.

- [01](RESEARCH.md#ko-01) · OpenAI Codex · `gpt-6.3-astra` · `high` → `ultra`
- [02–08](RESEARCH.md#ko-02) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [05](RESEARCH.md#ko-05) · Anthropic Claude Code · `claude-fable-5-2` · `max`, `medium` (중단·정리만)
- [05–08](RESEARCH.md#ko-05) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [저장소 이전](RESEARCH.md#ko-transfer) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

문헌을 인용할 때는 원저작과 정정을 함께 확인하세요. 코드를 인용할 때는 사용한 커밋과 사례 ID를 명시합니다.

[Apache-2.0](LICENSE) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
