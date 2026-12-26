# Relatos de tentativas de mediação e centralidade de intermediação

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

A, B e C se conhecem entre si. Nessa rede de três pessoas, a centralidade de intermediação de C é zero. Segundo o relato, quando surgiu um conflito entre A e B, C tentou ajudar as duas partes a chegar a um acordo por conta própria. Não se sabe se houve acordo.

O exemplo é fictício. Vamos testar uma regra que propomos para interpretar um número. Não temos dados observados sobre a frequência das tentativas de mediação nem sobre o sucesso delas.

## O que Simmel escreveu

Na [segunda parte de seu artigo de 1902](https://doi.org/10.1086/211128), Simmel observa que uma terceira pessoa pode fortalecer uma relação já existente (pp. 166–167). Uma pessoa imparcial pode facilitar um acordo e deixar a decisão nas mãos das partes (pp. 167–169 e 172–173). Até a maneira de ouvir pode fazer diferença (p. 170). Quando tem autoridade para decidir, a terceira pessoa exerce outro papel, embora na prática a distinção possa ser pouco clara.

Lemos esses trechos na [transcrição da Universidade Brock](https://brocku.ca/MeadProject/Simmel/Simmel_1902b.html). O registro da revista nos permitiu confirmar apenas os dados bibliográficos. Não comparamos a transcrição com imagens das páginas originais. Esses trechos não apresentam nenhuma fórmula baseada nos caminhos mais curtos. **A equivalência que examinamos a seguir é uma proposta nossa.**

## Uma posição na rede e um relato

Mantemos dois registros separados.

1. **Antes do conflito.** Uma linha indica que duas pessoas se conheciam nos 30 dias anteriores. A rede se limita a três pessoas e os três pares possíveis foram observados. As linhas não têm direção e cada uma mede uma unidade.
2. **Durante o conflito.** Um relato à parte indica que C tentou ajudar A e B a chegar a um acordo por conta própria (`yes`), diz explicitamente que C não tentou (`no`) ou deixa a questão em aberto (`unknown`). O relato pode conter erros. Na ausência de relato, a resposta continua desconhecida.

A pontuação de C é a proporção dos caminhos mais curtos entre A e B que passam por C. Excluímos as extremidades, usamos a pontuação sem normalização e atribuímos zero a um par sem conexão. Em uma rede de três pessoas, se C não puder ser a origem nem o destino do caminho, só resta o par formado por A e B.

| Vínculos anteriores | Relato sobre C | Pontuação de C | Vale a regra de que a pontuação é positiva se e somente se o relato diz que sim? |
| --- | --- | ---: | --- |
| AB, AC, BC | Sim | 0 | Não. Uma pontuação positiva não é necessária. |
| AC, BC | Não | 1 | Não. Uma pontuação positiva não é suficiente. |
| AB, AC, BC | Não | 0 | Sim, neste caso. |
| AC, BC | Não se sabe | 1 | Não é possível decidir. |

**Por que essa distinção importa.** A primeira e a terceira linha mostram a mesma rede. Qualquer regra que leve em conta apenas essa rede dará a mesma resposta nos dois casos. Por isso, não conseguirá acertar sempre quando os relatos forem opostos. Essa conclusão depende de admitirmos ambos os relatos para a mesma rede. Ela não nos diz com que precisão a pontuação prevê o comportamento em uma população específica.

Se C conhece ambas as partes e excluímos os relatos inconclusivos, restam duas redes, com ou sem AB. Admitimos tanto “sim” quanto “não” para cada rede. Há 2 × 2 = 4 maneiras de atribuir uma resposta fixa a cada rede. Testamos todas. Cada uma erra em dois dos quatro casos. A conclusão depende de admitir as duas respostas para a mesma rede.

## O que muda quando as linhas têm comprimentos diferentes?

Mantemos o triângulo e o relato inalterados. Atribuímos uma unidade de comprimento a AC e outra a BC. Se percorrer AB custar uma, duas ou três unidades, a pontuação de C será 0, ½ ou 1, respectivamente. Quando o custo é dois, os dois caminhos têm o mesmo comprimento. Esses custos são hipotéticos. Tratar a intensidade de uma amizade como distância exigiria uma justificativa à parte.

## Como reproduzir a verificação

Você precisa de Python, Node.js e NetworkX. O Python inclui o SQLite. Execute o comando a seguir na pasta raiz do repositório.

```sh
python examples/02-third-party/check.py
```

Os resultados de [Python](triad.py), [JavaScript](triad.mjs) e [SQL](triad.sql) coincidem com os de referência nas 24 combinações de 8 redes com 3 relatos possíveis. Para obter a referência, o [NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.centrality.betweenness_centrality.html) calcula os caminhos mais curtos e as pontuações. O [programa de verificação](check.py) compara a previsão com o relato e classifica cada caso.

Cada implementação produz 8 casos que satisfazem a regra, 8 contraexemplos e 8 casos em aberto. Mesmo que a previsão fosse sempre a de que C não tentou mediar, os totais seriam os mesmos. Essas contagens decorrem do desenho do exercício e não estimam a precisão da regra. As sete verificações adicionais sobre distâncias abrangem quatro redes ponderadas distintas. As versões usadas constam em `SOURCES.md`.

**Próxima pergunta para um estudo empírico.** Entre as pessoas que ocupavam a mesma posição na rede, quais foram convidadas a mediar o conflito, quais tentaram e quais tinham autoridade para decidir? São três observações distintas.

[Fontes, conferência da edição e contribuições da IA](SOURCES.md#pt-br) · [Voltar a wom](../../README.pt-BR.md)

[Implementação e revisão](../../RESEARCH.md#pt-br-02) · OpenAI Codex · `gpt-6.3-astra` · `ultra` · a sessão principal e cinco sessões de apoio
