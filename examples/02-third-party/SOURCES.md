# wom · 02 · 문헌 대조 / Source audit · 2026-12-24

[한국어](#ko) · [English](#en) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="ko"></a>

## 한국어

**검증한 범위.** 짐멜의 논문 제2부에서 제3자의 역할을 다룬 대목을 검토했습니다 [1]. 프리먼 논문은 서지와 쪽수를 확인했고 계산은 NetworkX의 정의와 대조했습니다 [2]. 짐멜이 매개중심성 공식을 만들었다거나 프리먼이 이 논문을 직접 인용했다는 근거는 확인하지 못했습니다.

**어떤 판본을 인용했을까요?** 버트 [3]는 340쪽에서 두 연구자를 언급합니다. 참고문헌 365쪽의 짐멜 저작은 1955년판입니다. 363쪽에는 프리먼 논문의 쪽수가 35–40으로 인쇄돼 있지만, 해당 학술지 목차 [2]는 35–41입니다. 여기서는 목차를 따릅니다.

**직접 인용의 예.** Opper와 Zou [4]는 가설 2에 앞서 짐멜의 170쪽을 인용합니다. 상대와 공통으로 아는 사람이 다른 관점을 전할 가능성을 논하고, 특정 상대가 관계망에 얼마나 얽혀 있는지 버트의 관계별 제약 지표로 측정합니다. 우리의 매개중심성 실험과는 다른 측정입니다. 이 연구의 실증 결과는 재현하지 않았습니다. 후속 두 편 [5–6]은 인용 연결만 확인했습니다.

연구자가 주제와 공개 원칙을 정했습니다. OpenAI Codex가 가설·문헌 대조·구현·번역과 검사를 분담했고 별도 Codex 검토에서 상수 예측과의 비교를 추가했습니다. Claude와 외부 전문가의 검토는 받지 않았습니다. 아래에 서지와 실행 환경을 기록합니다.

[구현과 검토](../../RESEARCH.md#ko-02) · OpenAI Codex · `gpt-6.3-astra` · `ultra` · 실행 기록에서 주 세션과 보조 세션 5개의 설정을 확인했다.

[← wom](README.md)

<a name="en"></a>

## English

**Scope.** We examined the third-party passages of Simmel’s part II [1]. We verified the bibliographic details and page range of Freeman [2] and checked the calculation against NetworkX. We have not established that Simmel formulated betweenness or that Freeman directly cited this article.

**Which edition?** Burt [3] mentions both scholars on p. 340. On p. 365, the Simmel entry is the 1955 book. On p. 363 the printed Freeman entry gives 35–40. We use 35–41 from the journal’s issue contents [2].

**A direct citation.** Before hypothesis 2, Opper and Zou [4] cite Simmel p. 170 in a discussion of how mutual contacts can bring a different perspective. Their measure of embeddedness is Burt’s contact-specific constraint. Our example measures betweenness. We did not reproduce their empirical results. For [5–6] we checked only citation links.

The initiator selected the topic and disclosure rules. OpenAI Codex sessions developed the hypothesis, audited sources, implemented, translated and tested. A separate Codex review prompted the constant-prediction comparison. No Claude or external expert review. References and environment follow.

[Implementation and review](../../RESEARCH.md#en-02) · OpenAI Codex · `gpt-6.3-astra` · `ultra` · Session records confirm the settings for the lead and five supporting sessions.

[← wom](README.en.md)

<a name="ja"></a>

## 日本語

**確認範囲。** ジンメル論文第2部の第三者に関する箇所を読みました [1]。フリーマン [2] は書誌と掲載ページを確認し、計算は NetworkX と照合しました。ジンメルが媒介中心性の式を考案したことも、フリーマンがこの論文を直接引用したことも確認できていません。

**版の違い。** バート [3] は340頁で両者に言及します。365頁のジンメルの文献は1955年版です。363頁にはフリーマン論文が35–40頁と印刷されていますが、ここでは掲載誌の目次 [2] に従い35–41頁とします。

**直接引用。** Opper と Zou [4] は仮説2の前でジンメルの170頁を引用し、共通の知人から別の視点が得られる可能性を論じます。相手の埋め込みを測るのはバートの相手別の制約指標です。本例の媒介中心性とは異なります。実証結果の再現はしていません。[5–6] は引用関係のみを確認しました。

発案者が主題と公開方針を決め、OpenAI Codex が仮説、文献照合、実装、翻訳、検査を担当しました。別の Codex による検討を受け、同じ回答を返す規則との比較を加えました。Claude と外部専門家による査読はありません。書誌と環境は下記のとおりです。

[実装と検証](../../RESEARCH.md#ja-02) · OpenAI Codex · `gpt-6.3-astra` · `ultra` · 主セッションと補助セッション5件の設定を実行記録で確認した。

[← wom](README.ja.md)

<a name="es"></a>

## Español

**Alcance.** Estudiamos los pasajes sobre la tercera persona en la segunda parte del artículo de Simmel [1]. Verificamos los datos bibliográficos y las páginas de Freeman [2] y contrastamos el cálculo con NetworkX. No hemos comprobado que Simmel formulara la centralidad de intermediación ni que Freeman citara directamente este artículo.

**Ediciones.** Burt [3] menciona a ambos autores en la p. 340. La referencia a Simmel de la p. 365 corresponde al libro de 1955. Para Freeman, la p. 363 indica 35–40. Usamos 35–41 según el índice de la revista [2].

**Cita directa.** Antes de la hipótesis 2, Opper y Zou [4] citan la p. 170 de Simmel al tratar cómo los contactos compartidos pueden aportar otra perspectiva. Miden la integración de un contacto mediante la restricción específica de Burt. Nuestro ejemplo mide intermediación. No reprodujimos sus resultados empíricos. Para [5–6] solo verificamos las citas.

Quien inició el proyecto eligió el tema y las reglas de publicación. OpenAI Codex se encargó de la hipótesis, las fuentes, la implementación, las traducciones y las pruebas. Otra revisión de Codex motivó la comparación con una respuesta constante. No hubo revisión de Claude ni de especialistas externos. Las fuentes y el entorno figuran abajo.

[Implementación y revisión](../../RESEARCH.md#es-02) · OpenAI Codex · `gpt-6.3-astra` · `ultra` · Los registros confirman la configuración de la sesión principal y de las cinco sesiones de apoyo.

[← wom](README.es.md)

<a name="pt-br"></a>

## Português (Brasil)

**Escopo.** Examinamos os trechos sobre a terceira pessoa na parte II do artigo de Simmel [1]. Conferimos os dados bibliográficos e as páginas de Freeman [2] e comparamos o cálculo com o NetworkX. Não confirmamos que Simmel tenha formulado a centralidade de intermediação nem que Freeman tenha citado diretamente esse artigo.

**Edições.** Burt [3] menciona os dois autores na p. 340. A referência a Simmel na p. 365 é o livro de 1955. A p. 363 indica 35–40 para Freeman. Adotamos 35–41 conforme o sumário do periódico [2].

**Citação direta.** Antes da hipótese 2, Opper e Zou [4] citam a p. 170 de Simmel ao discutir como contatos em comum podem trazer outra perspectiva. Medem a inserção de um contato na rede pela restrição específica de Burt. Nosso exemplo mede intermediação. Não reproduzimos os resultados empíricos. Em [5–6] conferimos apenas os vínculos de citação.

Quem iniciou o projeto escolheu o tema e as regras de publicação. O OpenAI Codex cuidou da hipótese, das fontes, da implementação, das traduções e dos testes. Outra revisão do Codex motivou a comparação com uma resposta constante. Não houve revisão do Claude nem de especialistas externos. As fontes e o ambiente estão abaixo.

[Implementação e revisão](../../RESEARCH.md#pt-br-02) · OpenAI Codex · `gpt-6.3-astra` · `ultra` · Os registros confirmam a configuração da sessão principal e das cinco sessões de apoio.

[← wom](README.pt-BR.md)

---

### 문헌 / References / 文献 / Referencias / Referências

1. Simmel, G. (1902). [The Number of Members as Determining the Sociological Form of the Group. II](https://www.journals.uchicago.edu/doi/abs/10.1086/211128). *American Journal of Sociology*, 8(2), 158–196. [University transcription, pp. 166–170, 172–173](https://brocku.ca/MeadProject/Simmel/Simmel_1902b.html).
2. Freeman, L. C. (1977). [A Set of Measures of Centrality Based on Betweenness](https://doi.org/10.2307/3033543). *Sociometry*, 40(1), 35–41. [Issue contents](https://www.jstor.org/stable/i352126).
3. Burt, R. S. (1997). [The Contingent Value of Social Capital](https://www.jstor.org/stable/2393923). *Administrative Science Quarterly*, 42(2), 339–365. See pp. 340, 363, 365. The item cited on p. 365 is G. Simmel (1955), *Conflict and the Web of Group Affiliations*, Free Press.
4. Opper, S., & Zou, N. (online 2023). [Trust in Difficult People: A Social Network Perspective](https://onlinelibrary.wiley.com/doi/10.1111/joms.12996). *Journal of Management Studies*. Hypothesis 2 and contact-specific constraint. [Crossref](https://api.crossref.org/works/10.1111/joms.12996) · `e_1_2_9_85_1`.
5. Hoffman, M., Stadtfeld, C., & Elmer, T. (2025). [Dyadic Isolation in Social Interactions: The Role of Depressive Symptoms](https://doi.org/10.1177/01902725241276407). *Social Psychology Quarterly*, 88(2), 249–270. [Crossref](https://api.crossref.org/works/10.1177/01902725241276407) · `e_1_3_4_56_1`.
6. Battiston, F., et al. (2025). [Higher-order interactions shape collective human behaviour](https://doi.org/10.1038/s41562-025-02373-5). *Nature Human Behaviour*, 9, 2441–2457. [Crossref](https://api.crossref.org/works/10.1038/s41562-025-02373-5) · `2373_CR14`.

### 실행 환경 / Environment / 実行環境 / Entorno / Ambiente

- Python 3.12.10 · Node.js 24.14.0 · SQLite 3.49.1 · [NetworkX 3.6.1](https://pypi.org/project/networkx/3.6.1/) (BSD-3-Clause).
- `python -m pip install networkx==3.6.1` (isolated Python 3.12 environment).
- `python examples/02-third-party/check.py`
- OpenAI Codex · `gpt-6.3-astra` · `ultra`. Later checks of session metadata confirmed these settings for the lead and all five supporting sessions. Their tasks included source checks, implementation, review and translation.
