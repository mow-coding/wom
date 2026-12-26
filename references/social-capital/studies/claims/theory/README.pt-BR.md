# Dez argumentos sobre laços e recursos

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[Notas sobre os estudos](../../theory/README.pt-BR.md) · [Python](rules.py) · [JavaScript](rules.mjs) · [JSON](cases.json) · [check.py](check.py)

Uma mudança no comportamento relatado não implica necessariamente uma mudança de amizades. R13 apresenta três trajetórias com contagens idênticas. A primeira frase de cada seção identifica uma questão suscitada pela obra. O código verifica consequências condicionais em exemplos sintéticos do projeto.

<a name="f06"></a>

## [F06](../../../CATALOGUE.md#f06) · Fechamento intergeracional

[Coleman (1988), S106–S107, S113](../../theory/README.pt-BR.md#f06)

O contato entre pais de crianças que são amigas pode facilitar a supervisão conjunta.

**Pressupostos do modelo** · `closure(friend_parents, contacts)` · A cada criança associa-se um dos pais. Entre os pares de pais cujos filhos são amigos, contam-se os que se comunicam.

**Comparação e limites** · Um único contato entre pais pode fechar 0 ou 1 desses pares. Se o contato não foi observado, o fechamento é desconhecido. O fechamento não garante a aplicação de sanções nem a permanência na escola.

<a name="r05"></a>

## [R05](../../../CATALOGUE.md#r05) · Força dos laços e tipos de apoio

[Wellman & Wortley (1990), 562, 566–567](../../theory/README.pt-BR.md#r05)

As pessoas recorrem a laços distintos conforme o tipo de apoio.

**Pressupostos do modelo** · `support([[intimate, voluntary, contexts, helps], …])` · Um laço forte satisfaz pelo menos 2 critérios entre intimidade, convívio voluntário e contato em pelo menos 3 de 9 contextos. Varia-se o tipo de apoio nos mesmos 3 laços.

**Comparação e limites** · Entre os laços fortes, a proporção que fornece apoio emocional é 1. Entre os que fornecem esse apoio, a proporção de laços fortes é 2/3. O apoio financeiro vem apenas dos demais laços. As proporções são ilustrativas.

<a name="f10"></a>

## [F10](../../../CATALOGUE.md#f10) · Fontes e resultados

[Portes (1998), 5 n. 2, 6, 19–21](../../theory/README.pt-BR.md#f10)

Há circularidade quando se define o capital social pela ajuda recebida e se usa esse capital para explicar a obtenção da ajuda.

**Pressupostos do modelo** · `loan([[id, willing, means], …], received)` · Para uma pessoa que solicita um empréstimo, registram-se separadamente a disposição e a capacidade de cada contato para emprestar o valor integral. Excluem-se empréstimos conjuntos.

**Comparação e limites** · Pode não haver empréstimo porque ninguém quer emprestar ou porque a disposição e os meios se encontram em pessoas diferentes. Mesmo quando coincidem, o recebimento exige uma observação própria. Se houve um empréstimo que ninguém da lista poderia conceder, `unlisted` indica a omissão na lista.

<a name="f11"></a>

## [F11](../../../CATALOGUE.md#f11) · Acesso e mobilização

[Lin (1999), 471–473, 480](../../theory/README.pt-BR.md#f11)

As posições acessíveis na rede podem diferir da posição do contato mobilizado na procura de emprego.

**Pressupostos do modelo** · `resources([[id, status], …], used)` · Em uma escala hipotética de 0 a 100, compara-se a maior pontuação acessível com a de um contato efetivamente mobilizado.

**Comparação e limites** · Com um máximo de 80, a pessoa pode mobilizar um contato com 80 ou 40 pontos ou não recorrer a ninguém. O acesso não determina a posição ocupacional alcançada.

<a name="f12"></a>

## [F12](../../../CATALOGUE.md#f12) · Comparações entre canais de busca e dentro de cada canal

[Lin (2001), 92–93](../../theory/README.pt-BR.md#f12)

Recorrer a um contato e dispor dos recursos desse contato são questões distintas. O cotejo independente do capítulo está pendente.

**Pressupostos do modelo** · `attainment([[route, status], …])` · Consideram-se apenas pessoas que conseguiram emprego por um único canal, formal ou pessoal. O segundo grupo é subdividido segundo o status de quem ajudou.

**Comparação e limites** · A diferença média entre os grupos com contatos de status alto e baixo permanece em +30 pontos. Com a mudança de composição, a diferença entre o canal pessoal e o formal passa de −5 para +2,5. Não se estimam probabilidades de emprego nem efeitos causais.

<a name="f17"></a>

## [F17](../../../CATALOGUE.md#f17) · Capital social de ligação e de ponte

[Putnam (2000), ch. 1, web ed., 14](../../theory/README.pt-BR.md#f17)

As duas dimensões podem coexistir em graus diferentes em um grupo.

**Pressupostos do modelo** · `dimensions([[same_area, cross_job], …])` · Para cada par, registra-se se as pessoas moram no mesmo bairro e se têm ocupações distintas. São indicadores indiretos escolhidos para o exemplo.

**Comparação e limites** · Entre 3 laços, 2 podem ser locais e 1 unir ocupações distintas. A interseção pode conter 0 ou 1 laço. Não se medem a confiança nem a circulação de informações.

<a name="r13"></a>

## [R13](../../../CATALOGUE.md#r13) · Visões de mundo e composição das amizades

[Vaisey & Lizardo (2010), 1602–1605](../../theory/README.pt-BR.md#r13)

Os autores propõem que amizades com pessoas cujo comportamento é incompatível com a própria visão de mundo se desfazem mais rapidamente.

**Pressupostos do modelo** · `change(before, after) · [id, behavior, report]` · Adolescentes dos Estados Unidos relataram o comportamento de até 5 amigos. Apenas o exemplo acrescenta identificadores, comportamento efetivo e compatibilidade com a visão de mundo.

**Comparação e limites** · A contagem relatada pode cair de 1 para 0 por substituição, mudança de comportamento ou mudança no relato. Ao reatribuir a compatibilidade, pode-se inverter a diferença entre as taxas de saída com os mesmos relatos. Sair da lista não implica o fim da amizade.

<a name="r07"></a>

## [R07](../../../CATALOGUE.md#r07) · Intimidade e troca em laços de curta duração

[Desmond (2012), 1311, 1316–1318, 1328–1329](../../theory/README.pt-BR.md#r07)

Em Milwaukee, observaram-se laços breves com interações intensas.

**Pressupostos do modelo** · `exchange(events) · A>B, B>A` · Em um episódio entre duas pessoas que acabaram de se conhecer, preserva-se a sequência de códigos de intimidade, tempo considerável em conjunto, direção das transferências, compromissos, desistências e encerramento observado.

**Comparação e limites** · Voltar atrás após assumir um compromisso não constitui transferência no sentido inverso. O fim da observação não comprova o fim do laço. As transferências nos dois sentidos podem ter valores diferentes e os códigos não bastam para classificar o laço.

<a name="r22"></a>

## [R22](../../../CATALOGUE.md#r22) · Personalidade, direção e percepção

[Selden & Goodie (2017 proof), 1–2, 6–8, 17](../../theory/README.pt-BR.md#r22)

A personalidade pode se relacionar de modos distintos com a posição na rede e com a percepção da estrutura.

**Pressupostos do modelo** · `perception(ego, nominations, perceived)` · Comparam-se as indicações registradas e os vínculos percebidos. Compara-se A, com nível alto de um traço hipotético, à média de B e C, com níveis baixos.

**Comparação e limites** · Ao inverter as setas, as diferenças nas indicações feitas e recebidas passam de (−1, +2) para (+2, −1), mesmo mantendo fixa a percepção. O registro é uma referência e não permite inferir efeitos causais da personalidade.

<a name="r03"></a>

## [R03](../../../CATALOGUE.md#r03) · Composição da rede pessoal

[Brashears, Brashears & Harder (2020), 367–369, 375](../../theory/README.pt-BR.md#r03)

A diversidade depende de quem se compara. Na revisão da versão 06, o texto completo foi cotejado.

**Pressupostos do modelo** · `composition(ego, alters)` · Mantêm-se fixas as categorias X, X, X, Y dos interlocutores. Comparam-se as diferenças em relação à pessoa entrevistada com as diferenças entre pares de interlocutores. O segundo indicador é uma alternativa do projeto.

**Comparação e limites** · Ao mudar a categoria da pessoa entrevistada de X para Y, a proporção de contatos diferentes dela passa de 1/4 para 3/4. A proporção de pares heterogêneos permanece em 1/2. Não se inferem a capacidade de recordar nem a diversidade da rede inteira.

## Reprodução

Cada linha contém o identificador da referência, o nome do caso, os argumentos da função e o resultado esperado. As duas linguagens verificam 3 casos e 1 entrada inválida por obra, além de 99 variações de R05, F12 e R22. Proporções com denominador zero ficam indefinidas. A tolerância absoluta é de 10⁻¹².

```sh
python -B references/social-capital/studies/claims/theory/check.py
```

- [Implementação, comentários, tradução e verificações internas da versão 06](../../../../../RESEARCH.md#pt-br-06) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [Revisão da versão 06 e implementação da 07](../../../../../RESEARCH.md#pt-br-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Revisão independente da versão 07](../../../../../RESEARCH.md#pt-br-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
