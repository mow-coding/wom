# Mensuração das oportunidades de intermediação, do status e da mobilidade

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Intermediação, mobilidade e saúde](../../applied/README.pt-BR.md)

Cada seção apresenta um argumento da literatura e um contraste com dados sintéticos elaborado para este projeto. Os cálculos examinam as consequências de alterar um pressuposto. Os modelos não foram reestimados com os dados originais.

Na revisão da versão 06, as sete obras foram cotejadas com seus textos. O apêndice on-line de C02 não pôde ser consultado. O escopo da revisão e os participantes da versão 07 estão no [registro de pesquisa](../../../../../RESEARCH.md#pt-br). Outros argumentos estão em [Argumentos de 28 obras](../../arguments/README.pt-BR.md).

<a name="f15"></a>

## [F15](../../../CATALOGUE.md#f15) · Laços e atos de intermediação

Segundo Stovel e Shaw, pessoas que já se conhecem podem recorrer à intermediação para um novo fim. O papel do intermediário pode persistir após o encerramento de uma oportunidade específica. (p. 141, 145–146)

`opportunities` · Para a mesma díade, distinguem-se os projetos possíveis, a colaboração direta antes e depois e as apresentações feitas pelo intermediário. Se duas pessoas que colaboravam em A passam a colaborar também em B, encerra-se a oportunidade em B e permanece a de C. Essa mudança também pode ocorrer sem uma apresentação. Observar a rede em dois momentos não basta para identificar o ato de intermediação.

<a name="c01"></a>

## [C01](../../../CATALOGUE.md#c01) · A curva em U invertido e o intervalo observado

A centralidade de autovetor das empresas de investimento e distribuição de filmes no ano anterior foi associada ao público médio por lançamento. A relação descrita foi positiva no primeiro período e em U invertido no segundo. (p. 264–268, 276–278)

`support` · Com os coeficientes do segundo período, as inclinações de 2,15x − 2,54x² nos extremos indicam um máximo interno no intervalo observado [0; 0,861] da tabela 3 e um declínio contínuo no intervalo hipotético [0,5; 1]. O cálculo é suspenso se a defasagem não for de 1 ano. Só duas empresas ficam acima do máximo de 0,423 e os dois coeficientes alcançam apenas o nível p < 0,10, de modo que o máximo não serve como limiar do setor. A diferença entre os dois períodos é [comparada separadamente](../../arguments/README.pt-BR.md#c01).

<a name="c02"></a>

## [C02](../../../CATALOGUE.md#c02) · Status individual e histórico da equipe

Tanto o status derivado da ordem dos créditos quanto as indicações anteriores da equipe estiveram associados à indicação do intérprete. (p. 36–39, 43)

`billing` · Em cada filme dos 5 anos anteriores, contam-se os arcos de quem aparece depois nos créditos para quem aparece antes. Aplicar aos elencos anteriores a restrição aos 10 primeiros papéis pode reduzir de 10 para 9 o grau de entrada de quem encabeça o elenco. Quando as contagens de colegas de elenco e roteiristas com indicações anteriores e o indicador correspondente de direção passam de 0 a 1, a diferença condicional no logaritmo das chances é de 1,746. A contagem de arcos não reproduz a centralidade alfa. A seleção da equipe continua sendo uma explicação possível.

<a name="c04"></a>

## [C04](../../../CATALOGUE.md#c04) · Avaliações recebidas e primeira interrupção dos estudos

Quanto maior a soma das avaliações de proximidade atribuídas pelos colegas que indicaram o estudante como alguém a quem recorrer, menor o risco instantâneo estimado da primeira interrupção. (p. 36–41)

`retention` · Duas indicações podem somar 5 ou 2 pontos. Mantidas as demais covariáveis, a razão de riscos instantâneos em relação à pontuação 0 é exp(−0,103 × soma). Se faltar uma avaliação, conserva-se apenas a contagem. Interromper os estudos no segundo semestre e retornar depois resulta no mesmo tempo de análise que permanecer matriculado até o fim do acompanhamento no segundo semestre. Somente o segundo caso apresenta censura à direita.

<a name="c05"></a>

## [C05](../../../CATALOGUE.md#c05) · Tipos de ajuda solicitada

As alunas que receberam mais indicações variaram conforme a questão envolvesse dificuldades acadêmicas ou relações entre colegas. (p. 926–927, 930–931)

`nominations` · Em cada lista, o índice da linha identifica quem fez a indicação e os elementos identificam as pessoas indicadas. Classificam-se as contagens positivas sem pular posições após empates. Mesmo com primeiras colocadas distintas, as 2 primeiras posições podem incluir as mesmas duas alunas. A regra de classificação é nossa. As indicações não comprovam que a ajuda foi prestada.

<a name="c06"></a>

## [C06](../../../CATALOGUE.md#c06) · Mobilidade estudantil e intercâmbio de conhecimentos

A mobilidade internacional de estudantes serve de base para discutir o centro e a periferia das redes de conhecimento. O número de estudantes e a posição na rede são medidos separadamente. (p. 73–79, 82–86)

`destinations` · Em uma matriz sintética completa, as linhas representam origens e as colunas, destinos. Com um limiar de 5 estudantes, um destino que recebe 12 estudantes de 1 origem que atinge o limiar pode ter 0 ou 1 caminho de dois passos por essa origem. Excluem-se os retornos. A contagem não estima a centralidade beta nem comprova transferência de conhecimento ou aumento da desigualdade.

<a name="c07"></a>

## [C07](../../../CATALOGUE.md#c07) · Mobilidade e delimitação espacial

Nos registros de mudança em que consta apenas a pessoa responsável pelo domicílio, há distritos com muitas entradas e saídas. O registro não permite saber se essa pessoa mora sozinha. (p. 97–99, 103–107)

`moves` · Excluem-se as mudanças dentro do distrito e os registros com outros membros do domicílio. Entre distritos da mesma cidade, 9 entradas e 11 saídas resultam em saldo de −2. A inclusão de 5 entradas externas altera o saldo para +3. O saldo desses registros não mede a variação populacional total.

---

[Python](rules.py) · [JavaScript](rules.mjs) · [JSON](cases.json) · [check.py](check.py)

Execute o comando na raiz do repositório. Cada implementação é comparada com os resultados esperados para 36 casos. A tolerância absoluta é de `1e-12`. Usa-se `null` quando o resultado não está disponível e `invalid` para entradas fora do domínio especificado.

```sh
python -B references/social-capital/studies/claims/networks/check.py
```

- [Implementação, comentários, tradução e verificações internas da versão 06](../../../../../RESEARCH.md#pt-br-06) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [Revisão da versão 06 e implementação da 07](../../../../../RESEARCH.md#pt-br-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Revisão independente da versão 07](../../../../../RESEARCH.md#pt-br-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
