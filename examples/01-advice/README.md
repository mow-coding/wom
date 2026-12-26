# 설문 무응답과 명시적 비지명

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← wom](../../README.md) · [TSV](responses.tsv) · [Python](advice.py) · [JavaScript](advice.mjs) · [Perl](advice.pl) · [SQLite](advice.sql) · [SQL DDL](schema.sql)

조언을 구한 사람을 묻는 설문에서 A는 B와 C를, D는 B를 지명했다. B는 ‘아무도 없음’이라고 답했고 C는 응답하지 않았다. B를 지명한 사람은 적어도 2명이고, C의 응답에 따라 3명이 될 수 있다. C는 답하지 않았어도 지명받은 기록이 1건 있다.

| member | outgoing | incoming_observed | incoming_upper |
| --- | ---: | ---: | ---: |
| A | 2 | 0 | 1 |
| B | 0 | 2 | 3 |
| C | UNKNOWN | 1 | 1 |
| D | 1 | 0 | 1 |

입력은 두 열의 TSV다. 첫 열에 나온 식별자를 전체 명단으로 삼는다. 식별자는 영문자·숫자·밑줄·붙임표를 쓰며 대소문자를 구분한다. `NONE`과 `UNKNOWN`은 대소문자와 무관하게 이름으로 쓸 수 없고 응답 표지는 대문자만 허용한다. 중복 지명은 한 번만 센다. 빈 행, 여백, 자기 지명, 명단 밖 인물, 응답 표지와 지명의 혼용은 거부한다.

## 사례 실행

`member\tadviser` · LF / CRLF

Python, Node.js와 Perl이 필요하다. SQLite는 Python 내장 모듈로 실행한다. 네 구현은 각각 정상 사례 5건과 거부해야 하는 입력 16건을 대조한다.

```sh
python -B examples/01-advice/check.py
```

[NetworkX](compare_networkx.py) · [검토 범위와 AI 기여](../../RESEARCH.md#ko)

[구현과 검토](../../RESEARCH.md#ko-01) · OpenAI Codex · `gpt-6.3-astra` · 주 세션은 `high`에서 `ultra`로 바꿨다. 보조 세션 3개는 모두 `ultra`를 사용했다.
