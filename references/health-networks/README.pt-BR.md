# Relações sociais e saúde

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · **Português (Brasil)**

Morar só é suficiente para identificar o isolamento social? Perguntar com quem a pessoa mora, com quem conversa sobre assuntos importantes e a quem pode pedir ajuda permite observar vínculos distintos. Comparamos quem entra na contagem de cada estudo e quais conclusões ficam em aberto quando falta uma resposta.

[Perguntas e regras por estudo](STUDIES.pt-BR.md) · [34 referências](works.tsv) · [Conferência das citações](citation-map.tsv) · [08](../../RESEARCH.md#pt-br-08)

Consultamos os textos ou as páginas pertinentes de 32 das 34 obras. H17 apresenta um contraexemplo baseado no resumo. H32 tem apenas o registro bibliográfico. H28, H29 e H32 não têm contagem separada de citações. A reprodução dos resultados empíricos também exigiria os dados originais e os procedimentos de estimação.

## [H29](STUDIES.pt-BR.md#h29) · Quando falta uma resposta sobre o descanso

H29 recebe dois indicadores, um de descanso suficiente e outro de interferência no descanso, e as respostas a dois itens sobre a capacidade de descansar. Os itens usam códigos de 1 a 5. O código 0 indica ausência de resposta.

```python
from runpy import run_path

h29 = run_path("references/health-networks/portable/spec.py")["h29"]
assert h29(1, 0, 0, 3) == 1
assert h29(0, 1, 0, 3) == 0
assert h29(1, 0, 6, 3) == 99
```

No primeiro caso, o relato de descanso suficiente permite a classificação. No segundo, falta uma resposta necessária. No terceiro, um valor fora da faixa é rejeitado antes da classificação. Se não há informação sobre interferência, o diagnóstico dos dados de entrada aponta um dado ausente. A regra publicada ainda permite classificar o caso quando há relato de descanso suficiente.

[`printed`](contrasts/trends/contrasts.py) · [`diagnose`](portable/validation.py)

## [H20](STUDIES.pt-BR.md#h20) · Mudança de coeficiente entre modelos

No ano anterior à perda do cônjuge, o coeficiente passa de 0,334 no modelo 1 para −0,040 no modelo 2. Os autores relatam uma mudança significativa. A mudança dos asteriscos por si só não permite essa conclusão. Em 32 das 40 comparações, o radicando da fórmula impressa continua negativo mesmo levando em conta o arredondamento. Entre as mulheres, no período de três a sete anos antes da perda, a exclusão indicada no texto contradiz o valor de p entre parênteses.

[H20-tests.tsv](contrasts/limits/H20-tests.tsv) · [check.py](contrasts/limits/check.py)

## Como repetir as verificações

Execute os comandos na raiz do repositório com Python 3.10 ou superior e Node.js 18 ou superior. Por padrão, são executados Python, JavaScript e SQLite. Algumas verificações de ferramentas adicionais consultam resultados salvos.

```sh
python -B references/health-networks/check.py
python -B references/health-networks/contrasts/limits/check.py --study H20
```

## Programas e alcance das verificações

- [Python, JavaScript, SQL, R, Julia, Rust, C#, Java](portable/) · Implementamos uma regra por obra para 33 obras em oito linguagens. Dos 1.171 casos por linguagem, 281 têm resultados esperados definidos à mão. As versões partem de uma expressão comum. A concordância entre elas não garante a validade da interpretação. [281](portable/examples.txt) · [check.py](portable/check.py) · [run.json](portable/run.json)
- [Python, JavaScript](rules/coverage.tsv) · As implementações separadas em Python e JavaScript abrangem 87 regras e 573 casos comuns. Distinguimos a evidência usada na elaboração da regra da edição conferida posteriormente. Outras verificações abrangem modelos de estudos específicos e casos limite com respostas individuais. [573](rules/examples.jsonl) · [H01–H34](STUDIES.pt-BR.md)
- [Rattle](ports/) · [Lean](proofs/) · A verificação padrão confere execuções salvas de Rattle. Um teste opcional executa o subconjunto compatível com Rust. Os teoremas em Lean valem sob as definições e os pressupostos indicados. `python -B references/health-networks/check.py --rust`

### Requisitos para as execuções opcionais

Execute cada comando separadamente a partir deste diretório. Substitua o conteúdo entre os sinais de menor e maior pelos caminhos das ferramentas disponíveis.

| Comando | Ambiente de teste |
|---|---|
| `python -B portable/check.py --julia <julia>` | Executável do Julia 1.10.14 |
| `python -B portable/check.py --webr <npm-project>` | Diretório de um projeto npm com webR 0.6.1 e Node.js 24 |
| `python -B portable/check.py --native` | Rust estável e o compilador de C# do .NET Framework 4 no Windows |
| `python -B portable/check.py --java` | Docker com a imagem local do JDK 21 especificada no código de verificação |
| `python -B proofs/check.py --lean <lean>` | Executável do Lean 4.8.0. São verificados 26 teoremas, 566 cálculos e cinco variantes com erros deliberados. |
| `python -B ports/check.py --stage0 <rattle> --program main.rt` | Linux com a revisão indicada do código-fonte e o AnTT já compilado. O comando compila e executa 148 casos sem provar contratos. |

[Lean](proofs/run.json) · [Rattle](ports/run.json) · [stage0](ports/check.py) `--unproved`

## Localização das citações e identificação das obras

As 1.545 entradas impressas geram 1.543 chaves após a união de dois pares de duplicatas nas respectivas listas. Entre as 137 entradas cujo uso não foi confirmado, há nove correspondências provisórias. Cada código identifica uma posição na lista. A falta de identificador ou anotação não permite concluir que uma obra nunca foi citada.

H01-001 identifica a primeira entrada da lista de H01. Há 653 entradas com DOI ou PMID. Uma mesma obra pode aparecer em estudos diferentes mesmo após a junção de duplicatas em cada lista.

[citation-map.tsv](citation-map.tsv) · [citation-counts.tsv](citation-counts.tsv)

## [wom · 08](../../RESEARCH.md#pt-br-08)

- Implementação, tradução e verificações internas · OpenAI Codex · `gpt-6.3-astra` · `ultra`
- Três rodadas de revisão independente antes da publicação · Anthropic Claude Code · `claude-opus-5-6` · `high`

Após a terceira rodada, acrescentamos os testes estatísticos relatados pelos autores e novos contraexemplos. A versão pública e as traduções passaram por verificações internas. Não há registro de revisão acadêmica ou linguística por especialistas humanos.
