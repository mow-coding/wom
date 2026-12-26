# Correções e interpretação das estimativas

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Mensuração e inferência em redes sociais](../../README.pt-BR.md)

Antes de citar um número, confira quais variáveis explicam o resultado, de quem se mede o tempo e quais grupos e ajustes definem a comparação.

<a name="r31"></a>

## [R31](../../CATALOGUE.md#r31) · A amizade sozinha explicou 58% da variância da felicidade?

O resumo de Demir e Weitekamp (2007) permite atribuir essa parcela à amizade. A correção dos autores [X03](../../CATALOGUE.md#x03), p. 213, atribui 58% da variância das pontuações de felicidade ao **conjunto das variáveis do estudo**.

**Exemplo hipotético.** Comparamos regressões de mínimos quadrados ordinários com intercepto, as mesmas pessoas e a mesma resposta. Se retirar apenas as variáveis de amizade resulta em R² de 0,40 ou 0,55 e o modelo completo dá 0,58, o acréscimo é de 0,18 ou 0,03. Se os valores coincidem, é 0. Rejeitamos uma queda do R² comum ao adicionar variáveis na mesma amostra. O acréscimo real exige o modelo reduzido correspondente.

<a name="r15"></a>

## [R15](../../CATALOGUE.md#r15) · Entrar em outro grupo ou permanecer no mesmo?

McPherson, Popielarz e Drobnic (1992), pp. 159–165. Os participantes recordaram filiações de 1974–1989 e citaram até 5 contatos em 1989. Podem ter se conhecido depois do ingresso. Na tabela 1, modelo 1, mais um contato multiplica a espera até a próxima filiação por exp(−0,14) ≈ 0,869. Essa razão de tempos não indica probabilidade de ingresso nem razão de riscos instantâneos.

Para a permanência em um grupo, a tabela 2, modelo 1 dá exp(0,49) ≈ 1,632 por mais um contato interno e exp(−0,06) ≈ 0,942 por mais um externo. Mantidas as demais condições, acrescentar um de cada tipo dá 1,537. Substituir um externo por um interno dá 1,733.

**Diferença na p. 163.** Aos 40 anos, o termo quadrático é 0,05 × (1600/1000) = 0,08 na tabela e 0,001 × 1600 = 1,6 no texto. Somando cada valor a 4,76 − 0,06 × 40 e aplicando a exponencial, obtemos cerca de 11,47 e 52,46 meses. Falta a fórmula original de previsão para resolver a diferença.

<a name="r32"></a>

## [R32](../../CATALOGUE.md#r32) · Quais ajustes foram feitos nas razões de risco das figuras?

House, Landis e Umberson (1988), pp. 540–544, comparam a mortalidade nos níveis mais baixo e mais alto de integração social. As figuras 1 e 2, para homens e mulheres, ajustam **apenas por idade**. Em Alameda as razões são 2,44 e 2,81. O resumo multivariável da p. 541, próximo de 2,0, não fornece estimativas por sexo.

Para as mulheres de Tecumseh a figura dá 1,97. Subtrair esse valor dos extremos da faixa de 1,5–2,0 dá de −0,47 a +0,03. O ajuste não garante uma redução. A faixa não é identificada como intervalo de confiança.

**Exemplo hipotético.** Aplicar a razão dos homens de Alameda a riscos iniciais de 5% e 10% dá 12,2% e 24,4%, diferenças de 7,2 e 14,4 pontos percentuais. A saúde já prejudicada pode ter reduzido o contato. O efeito de aumentá-lo segue incerto.

## Como repetir os cálculos

Execute nesta pasta com Python 3.9 ou superior e Node.js 18 ou superior. [Python](check.py) compara seus resultados com os do [JavaScript](claims.mjs). Os três conjuntos coincidiram com tolerância absoluta de 10⁻¹². Cada programa rejeitou 10 entradas inválidas. Os modelos não foram reestimados com os dados originais.

```sh
python -B check.py
```

[OpenAI Codex · `gpt-6.3-astra` · `ultra` · Escopo da revisão e participação da IA](../../../../RESEARCH.md#pt-br)

[Etapas de revisão do conjunto da versão 05](../../../../RESEARCH.md#pt-br-05) · Anthropic Claude Code · `claude-fable-5-2` · `max` (conferência inicial), `medium` (interrupção e registro do andamento) · `claude-opus-5-6` · `high` (conferência complementar e parecer final)
