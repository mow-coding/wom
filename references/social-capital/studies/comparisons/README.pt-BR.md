# Processos compatíveis com as mesmas observações

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Mensuração e inferência em redes sociais](../../README.pt-BR.md)

Usamos exemplos fictícios para testar como as hipóteses afetam as conclusões.

<a name="f04"></a>

## [F04](../../CATALOGUE.md#f04)

O resumo sobre obtenção de status ocupacional abrange 399 homens com emprego. Imagine outra lista do mesmo tamanho. Sem conhecer a sobreposição, contamos entre 399 e 798 pessoas distintas. Tamanhos iguais não demonstram identidade nem independência das amostras.

<a name="r28"></a>

## [R28](../../CATALOGUE.md#r28)

O resumo trata dos laços e da percepção de segurança psicológica em uma equipe. Representamos a amizade e a percepção de segurança alta por variáveis binárias e observamos (0,0) e depois (1,1). Se cada variável muda uma vez em momentos diferentes, o estado intermediário pode ser (1,0) ou (0,1). Os extremos deixam a ordem em aberto.

<a name="r29"></a>

## [R29](../../CATALOGUE.md#r29)

Uma unidade de renda pode reunir várias pessoas. Para cada unidade, calcula-se sua participação na renda conjunta de cada par que ela forma com as demais unidades. Calcula-se a média dessas participações e eleva-se ao quadrado a diferença entre essa média e 0,5. A média desses quadrados entre todas as unidades é Q. A seção sobre a distribuição da renda domiciliar explicita que Q = 0,25 quando uma única unidade recebe toda a renda.

**Exemplo hipotético** · Para as rendas (10, 20, 40), Q é aproximadamente 0,03630 e permanece igual quando todas as rendas dobram. Para (0, 0, 10), Q = 0,25. Se pelo menos uma unidade tiver renda positiva, a participação média de cada unidade sem renda será 0 tanto ao se excluírem os pares que resultam em 0/0 quanto ao se atribuir participação 0 a ambas as unidades desses pares. Quando todas as rendas são 0, este exemplo deixa Q indefinido. O índice por si só não permite determinar se houve troca de cuidados por moradia.

<a name="r30"></a>

## [R30](../../CATALOGUE.md#r30)

O resumo relata melhora na previsão da competência social ao incluir a motivação além dos traços de personalidade. Para as mesmas três pessoas passamos de erros fictícios (1,−1,1) a (0,0,2.5). A soma dos erros absolutos cai de 3 para 2,5 e a dos erros quadráticos sobe de 3 para 6,25. Escolhemos esses critérios para o exemplo.

### [Python](check.py) · [JavaScript](claims.mjs)

Compare as duas implementações com os mesmos valores esperados. Execute o comando nesta pasta.

```sh
python -B check.py
```

[OpenAI Codex · `gpt-6.3-astra` · `ultra` · Escopo da revisão e participação da IA](../../../../RESEARCH.md#pt-br)

[Etapas de revisão do conjunto da versão 05](../../../../RESEARCH.md#pt-br-05) · Anthropic Claude Code · `claude-fable-5-2` · `max` (conferência inicial), `medium` (interrupção e registro do andamento) · `claude-opus-5-6` · `high` (conferência complementar e parecer final)
