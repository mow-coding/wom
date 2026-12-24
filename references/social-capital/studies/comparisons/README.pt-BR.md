# Caminhos diferentes para a mesma observação

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Guia de leituras sobre capital social e redes](../../README.pt-BR.md)

Usamos exemplos fictícios para testar como as hipóteses afetam as conclusões.

<a name="f04"></a>

## [F04](../../CATALOGUE.md#f04)

O resumo sobre obtenção de status ocupacional abrange 399 homens com emprego. Imagine outra lista do mesmo tamanho. Sem conhecer a sobreposição, contamos entre 399 e 798 pessoas distintas. Tamanhos iguais não demonstram identidade nem independência das amostras.

<a name="r28"></a>

## [R28](../../CATALOGUE.md#r28)

O resumo trata dos laços e da percepção de segurança psicológica em uma equipe. Representamos a amizade e a percepção de segurança alta por variáveis binárias e observamos (0,0) e depois (1,1). Se cada variável muda uma vez em momentos diferentes, o estado intermediário pode ser (1,0) ou (0,1). Os extremos deixam a ordem em aberto.

<a name="r29"></a>

## [R29](../../CATALOGUE.md#r29)

Seguindo a seção sobre a distribuição da renda domiciliar, formamos pares de cada unidade de renda com as demais. A unidade pode reunir várias pessoas. Para cada uma calculamos a média das suas participações na renda de cada par. Elevamos ao quadrado a distância dessa média até 0,5 e calculamos a média entre as unidades. Rendas de 10, 20 e 40 dão cerca de 0,03630, assim como o dobro de cada uma. Com 0, 0 e 10 o índice fica indefinido por causa de 0/0. Ele não demonstra uma troca de moradia por cuidados.

<a name="r30"></a>

## [R30](../../CATALOGUE.md#r30)

O resumo relata melhora na previsão da competência social ao incluir a motivação além dos traços de personalidade. Para as mesmas três pessoas passamos de erros fictícios (1,−1,1) a (0,0,2.5). A soma dos erros absolutos cai de 3 para 2,5 e a dos erros quadráticos sobe de 3 para 6,25. Escolhemos esses critérios para o exemplo.

### [Python](check.py) · [JavaScript](claims.mjs)

Compare as duas implementações com os mesmos valores esperados. Execute o comando nesta pasta.

```sh
python -B check.py
```
