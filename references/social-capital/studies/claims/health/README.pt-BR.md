# Território, relações sociais e saúde

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← wom](../README.pt-BR.md) · [05](../../review-05.tsv) · [JSON](cases.json) · [Python](rules.py) · [JavaScript](rules.mjs)

Distinguem-se as proposições dos trabalhos dos exemplos construídos para examiná-las. Salvo indicação em contrário, os dados são fictícios. Na revisão da versão 06, os textos completos de C15 e C11 foram cotejados. C09 permanece em suspenso porque seu texto não pôde ser consultado. O escopo da revisão e os participantes da versão 07 estão no [registro de pesquisa](../../../../../RESEARCH.md#pt-br). Outros argumentos estão em [Argumentos de 28 obras](../../arguments/README.pt-BR.md).

| Fonte e localização | Proposição | Implicação verificável e limites |
|---|---|---|
| [C09](../../../CATALOGUE.md#c09) · [177–179, 184–187](../../applied/README.pt-BR.md#c09) | Os recursos locais podem alcançar quem não participa de associações por meio do acesso a serviços ou de mudanças de comportamento. | Em uma população de 10 pessoas, com 6 associadas e 8 saudáveis, a proporção de pessoas saudáveis entre as não associadas pode variar de 50% a 100%. Com 2 associadas e 6 saudáveis, varia de 50% a 75%. As frequências marginais não permitem ordenar as localidades pela saúde dos não associados nem identificar efeitos indiretos. |
| [C23](../../../CATALOGUE.md#c23) · [152, 155–157](../../applied/README.pt-BR.md#c23) | A eficácia coletiva reúne coesão da vizinhança e expectativas compartilhadas de ação. Pode não haver necessidade de intervir. | Um item binário por dimensão gera duas proporções. Na ausência de intervenções, a taxa fica indefinida com 0 oportunidades e vale zero com 4. A taxa não permite recuperar as respostas. |
| [C10](../../../CATALOGUE.md#c10) · [Métodos, tabela 5 (2C)](../../applied/README.pt-BR.md#c10) | O estudo distingue o capital social de vínculo do capital social de ponte e estima a associação de ambos com a saúde autoavaliada. | Calculam-se as proporções ponderadas de participantes que atingem o limiar em grupos homogêneos ou heterogêneos. Separadamente, os coeficientes do modelo 2C da tabela 5 indicam que um acréscimo de 1 desvio padrão em um único índice, mantidas as demais condições, corresponde a uma diferença no logaritmo das chances de avaliar a saúde como regular ou ruim de −0,151 para o capital de vínculo e de −0,053 para o de ponte. O intervalo de 95% do segundo (de −0,129 a 0,023) inclui o 0, que indica ausência de diferença, por isso os dois não são somados. A associação com o capital de vínculo [varia conforme a raça](../../arguments/README.pt-BR.md#c10). As proporções não bastam para reconstruir os índices. |
| [C12](../../../CATALOGUE.md#c12) · [2251, 2255 (Fig. 4)](../../applied/README.pt-BR.md#c12) | A cessação do tabagismo pelo cônjuge associou-se a uma probabilidade menor de fumar. | A e B fumam inicialmente. A deixa de fumar em função do ambiente. B segue o ambiente ou A e inverte a resposta em 1 de cada 4 ocasiões. Os dois modelos geram frequências conjuntas de cessação (3,1,1,3). Se A parar de fumar por intervenção e a distribuição do ambiente for mantida, as probabilidades de B parar serão de 50% e 75%, respectivamente. As observações não distinguem os mecanismos. |
| [C16](../../../CATALOGUE.md#c16) · [476–481](../../applied/README.pt-BR.md#c16) | O estudo distingue frequência de contato e solidão e compara a evolução dos sintomas depressivos entre faixas etárias. | A entrada de uma pessoa com poucos sintomas no grupo de 75 anos ou mais pode reduzir a média em 1 ponto enquanto a média da coorte inicial sobe 1 ponto. Nessa coorte, analisam-se separadamente a redução do contato e o aumento da solidão. Esses cálculos descritivos não reproduzem as estimativas de efeitos fixos individuais. |
| [C15](../../../CATALOGUE.md#c15) · [9–10, 15–16](../../applied/README.pt-BR.md#c15) | A associação entre diversidade de papéis e função cognitiva pode ser não linear e variar ao longo do tempo. | Exige-se contato ao menos quinzenal com filhos não residentes e participação ao menos mensal em uma categoria de associações. Vários filhos que atendem ao critério contam como um único domínio. Na curva fictícia, a passagem de 4 para 5 domínios gera uma diferença de −2 ou 0 conforme a onda. Esses valores não são estimativas publicadas nem recomendações individuais. Como na [tabela 2](../../arguments/README.pt-BR.md#c15), o máximo se desloca com o tempo para um número maior. |
| [C11](../../../CATALOGUE.md#c11) · [71–73, 79–80](../../applied/README.pt-BR.md#c11) | O estudo relata associação entre confiança local e saúde após ajuste por características individuais. | Calcula-se a média das pontuações individuais de quem responde a pelo menos 3 dos 5 itens de confiança. Em duas localidades fictícias, as proporções de pessoas com saúde ruim são de 25% e 75%. Com pesos iguais para os dois estratos, ambas passam a 50%. O exemplo ilustra o efeito da composição sem refutar o estudo. |

## Entradas e saídas

- `nonmembers` · População, pessoas associadas, pessoas saudáveis → limites da proporção de pessoas saudáveis entre as não associadas.
- `efficacy` · Pares de respostas sobre coesão e expectativas, oportunidades e intervenções → duas proporções e taxa de intervenção.
- `groups` · Participação, semelhança (S) ou diferença (D) em três dimensões, peso → proporções de vínculo, ponte e outras. Em separado, variações dos índices → diferença no logaritmo das chances para cada índice.
- `cessation` · Os indicadores de cessação de A e B seguem a ordem 00, 01, 10 e 11. Em seguida vêm as probabilidades de cessação de B com o indicador de A fixado em 0 e 1.
- `ageing` · Cada linha contém duas medições de idade, sintomas, número de contatos e categoria de solidão da mesma pessoa.
- `roles` · As frequências 0, 1 e 2 indicam menos de uma vez ao mês, pelo menos uma vez ao mês mas menos de uma vez a cada duas semanas e pelo menos uma vez a cada duas semanas. d inclui os demais domínios e t indica a onda. `f(d,t) = (7 + 2t)d − d²`
- `community` · Cada linha contém itens de confiança, estrato e indicador de saúde ruim. Quem responde a poucos itens é excluído de todos os cálculos.

## [Verificação](check.py)

Executar na raiz do repositório. Python e JavaScript verificam separadamente 35 exemplos e 384 combinações de frequências marginais. `null` indica um valor indefinido ou ausente e `invalid`, erro de entrada.

```sh
python -B references/social-capital/studies/claims/health/check.py
```

- [Implementação, comentários, tradução e verificações internas da versão 06](../../../../../RESEARCH.md#pt-br-06) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- [Revisão da versão 06 e implementação da 07](../../../../../RESEARCH.md#pt-br-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [Revisão independente da versão 07](../../../../../RESEARCH.md#pt-br-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
