# 社会ネットワークの測定と推論

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

この資料では、観測された紐帯が社会的資源、仲介機会、集団間の接触をどのような条件で捉えられるかを検討する。原著の主張と計算のために追加した仮定を区別する。

[文献128件と訂正のお知らせ3件](CATALOGUE.md) · [文献管理ソフト用のRISファイル](references.ris) · [womのトップへ](../../README.ja.md)

## [論文の主張と実行可能な反例](studies/claims/README.ja.md)

[紐帯の強さ、制約、動員可能な資源、同類性](studies/core/README.ja.md)では4編の中心命題を比較する。友人の半数が同じ集団に属する場合、接触可能な人のうち同じ集団の割合が25%か75%かによって、基準との差は+25ポイントまたは−25ポイントになる。

[版と検証範囲](studies/review-05.tsv) · [版ごとの検証範囲とAIの担当](studies/claims/README.ja.md#coverage)

目録から選んだ主要文献28件のうち、Claude は05版の19件について原文または異版と照合した。9件は原文との照合が未了で、追加事例11件のうち4件も判断を保留した。06版の検証では27編の原文または異版を確認した。07版では[120の議論](studies/arguments/README.ja.md)を規則と事例に結びつけた。07版の検証範囲と担当は[研究記録](../../RESEARCH.md#ja)に示した。

実装間の一致と原文の読み取りの正確さを別々に検証する。5編の7項目を2組の判読記録と照合する。両実装に同じ誤りを入れる試験も3件用意した。

[TSV](studies/calculations/source-values.tsv) · [Python](studies/calculations/check.py) · [JavaScript](studies/core/rules.mjs) · [SQLite](studies/core/homophily.sql)

```sh
python -B references/social-capital/studies/core/check.py
python -B references/social-capital/studies/calculations/test_mutations.py
```

入力の型と計算精度を比較するため、R08はRustでも実装した。追加試験にはRust 2021に対応するコンパイラとリンカーが必要である。

[Rust](studies/ports/homophily.rs) · [R08](studies/core/README.ja.md#r08) · [JSON](studies/core/cases.json)

```sh
python -B references/social-capital/studies/ports/check.py
```

F02の二つの命題とR08の比較式は、AnTTでも証明した。隣接する強い紐帯をもつ強い紐帯はブリッジになりえず、三つ目の紐帯も強ければ、強い紐帯のまとまりはクリークになる。三つ目が弱いとそうならない四人の反例も示した。証明が示すのは、前提から結論が導かれることだけである。人々が実際にそう振る舞うか、文献を正しく写したかは示さない。

AnTTは、Anthropicが2026年12月に研究用として公開した言語[Rattle](https://github.com/anthropics/rattle)に付属する証明検査器である。コミット`3237c14`をLinuxでビルドして検査した。配布された実行ファイルがなく自分でビルドする必要があるため、任意の検査とした。

[Bridge](studies/ports/granovetter/src/Bridge.antt) · [Clique](studies/ports/granovetter/src/Clique.antt) · [Homophily](studies/ports/granovetter/src/Homophily.antt)

```sh
python -B references/social-capital/studies/ports/proofs.py path/to/rattle/antt
```

R08はRattleでも書いた。Rattleのコンパイラ全体はビルドせず、AnTTだけでコンパイルした。この方法は実行ファイルを作るだけで、関数の契約は証明しない。約17分かかり、メモリを4GBほど使う。

[Rattle](studies/ports/homophily.rt)

```sh
python -B references/social-capital/studies/ports/rattle.py path/to/rattle
```

## 分析単位と根拠

複数の知人から同じ求人を紹介されることがある。人数が変わらなくても全員が入れ替わることもある。人、関係、資源を区別して数え、いつ観察したかを示した。

[関係と資源](studies/theory/README.ja.md) · [仲介・移動・健康](studies/applied/README.ja.md) · [指名の向きと名簿の変化](studies/bridges/README.ja.md) · [訂正と数値の照合](studies/corrections/README.ja.md) · [同じ観察結果に至る異なる過程](studies/comparisons/README.ja.md)

最初の二つの解説はそれぞれ14編を扱う。下の計算結果は文献番号（例 F20）で探せる。論文の数値や仮想例を明示した条件の下で検算した。元データの再分析は行っていない。

本文と表が食い違う場合は両方を残した。友情と幸福に関する[要旨](CATALOGUE.md#r31)の58%は、[訂正記事](CATALOGUE.md#x03)によると研究変数全体の説明率である。

[主な計算を実行する](studies/calculations/check.py)

```sh
python -B references/social-capital/studies/calculations/check.py
python -B references/social-capital/studies/bridges/check.py
python -B references/social-capital/studies/corrections/check.py
python -B references/social-capital/studies/comparisons/check.py
```

## 問いから探す

| 研究上の問い | 関連する解説 |
| --- | --- |
| 仕事を探すとき、助けを求められる人と実際に助けてくれた人はどう違うのでしょうか。 | [資源、仲介、循環論法](concepts.md#ja) |
| つながりの強い人のうち何割が助けてくれたか。助けてくれた人のうち何割と強いつながりがあったか。この二つの割合はなぜ違うのでしょうか。 | [分母、友人の選択、関係の変化](measurement.md#ja) |
| 所属、指名の向き、標本数をどう確認するか | [関係の読み方を問う四つの事例](readings.md#ja) |
| 調査票に1人の名前しか書けないとき、ほかの人との関係をどう記録すればよいでしょうか。 | [質問数、指名できる人数の上限、欠測](questions.md#ja) · [相談相手の調査](../../examples/01-advice/README.ja.md) |
| 転居した人数を比較するとき、ソウルの二つの順位表で同じ行の数値を引き算してよいでしょうか。 | [都市、社会的役割、健康を研究するときの分析単位](context.md#ja) |
| 同じ人との関係が支えにも負担にもなるのでしょうか。 | [聞き取り、ネットワーク図、関係の背景](interpretation.md#ja) |
| 最初に誰に勧めたかによって、村全体の行動は変わったのでしょうか。 | [フィールド実験、波及効果、訂正のお知らせ](trials.md#ja) |

## 友人は同じでも、集団が違ったら

[Chettyらの論文 I](CATALOGUE.md#n37) の図2aでは、基準を下回る人たちの友人のうち、基準を上回る人が占める割合を2倍にして、地域間で経済的なつながりを比較しています。[論文 II](CATALOGUE.md#n38) では、集団内で誰と出会う機会があるかと、その中で誰と友人になるかを区別しています。

架空の例で考えてみましょう。基準はどちらの集団でも **母集団全体** の社会経済的地位の中央値に固定します。集団は基準を下回る私を含めて20人で、私の友人4人は全員この集団にいます。基準を上回る人の割合を、友人の中では `p`、集団全体では `e` とします。

| 集団 | 友人のうち基準を上回る割合 | 集団全体で基準を上回る割合 | 2p | 友人関係の形成における偏り 1 − p/e |
| --- | ---: | ---: | ---: | ---: |
| 甲 | 1/4 | 5/20 | 0.5 | 0 |
| 乙 | 1/4 | 10/20 | 0.5 | 0.5 |

乙では、友人の中で基準を上回る人の割合は、集団全体での割合の半分です。この差だけから個人の好みや差別の意図まではわかりません。ここでの `2p` も1人分の例です。論文の地域別の推定値を再現するには、対象となる人口の範囲と集計方法もそろえる必要があります。

[Python](exposure.py) と [SQL](exposure.sql) で6通りの計算結果を照合します。友人はいても基準を上回る人が1人もいなければ、`p = 0` になります。友人が1人もいないと分母が0になり、`p` は定義できません。`e = 0` の場合は偏りを計算できません。計算できない値は `null` のままにします。

## 友人同士が似ているのは、一方が他方を変えたからでしょうか

[長期観察研究](CATALOGUE.md#n01) を出発点に、[身長を使った反例を示す研究の表3](CATALOGUE.md#n02) を見てみましょう。友人の現在の身長にかかる係数は、第2列では0.18ですが、本人の以前の身長も考慮した第3列では0.01です。結果を述べるときには、表のどの列を使ったかも明記する必要があります。

[ShaliziとThomas](CATALOGUE.md#n03) は、観測できなかった特性が友人の選択と行動の両方に関わるとき、誰が誰を友人に挙げたかによる回帰係数の違いだけでは、影響の大きさを特定できないことを示しました。[Aralら](CATALOGUE.md#n09) は、観測した条件が似ている人を組にして比較し、それでも残る要因を論じています。[VanderWeele](CATALOGUE.md#n04) は、観測されていない要因の働きがどの程度強ければ結論が変わるかを検討しています。それほど強い働きが現実にありそうかどうかは、別に判断する必要があります。

**ここで作った反例** では、友人同士のAさんとBさんのもとに、2人宛ての招待状が1通届く確率は半分です。Aさんは初日、Bさんは2日目に参加できます。通常、Aさんは招待状が届けば参加し、届かなければ欠席します。

| Bさんが参加を決める基準 | 通常観察される (A, B) | Aさんを欠席に固定した場合のBさんの参加率 | Aさんを参加に固定した場合のBさんの参加率 |
| --- | --- | ---: | ---: |
| 招待状が届いたか | (0,0) または (1,1) が半々 | 50% | 50% |
| Aさんが参加したか | (0,0) または (1,1) が半々 | 0% | 100% |

招待状が届いたかどうかはそのままにして、Aさんの出欠だけを変えると、二つの説明から異なる予測が出ます。[Python](twins.py) と [JavaScript](twins.mjs) を使い、この仮定の下で計算結果を照合します。この例で扱う共通の原因は一つです。同類性についての一般定理の証明や、現実の効果の推定までは行いません。

## 古典から後続研究へ

- [Granovetter](CATALOGUE.md#f02) の弱い紐帯の議論と、[人脈の推薦と転職に関する実験](CATALOGUE.md#n05) を比較してみましょう。実験で無作為に変えたのは、プラットフォーム上で誰とのつながりを勧めるかです。共通の知人の数で測るか、交流の強さで測るかによって、転職との関連も異なりました。
- [同類性の総説](CATALOGUE.md#r08) を読んだら、[喫煙](CATALOGUE.md#n31) と [成績](CATALOGUE.md#n33) の研究で、いつ友人を選び、いつ行動が変わったのかを見てみましょう。[友人関係、相談相手、就職先の選好を扱うモデル](CATALOGUE.md#n36) では、人と人との関係と、人と企業との関係を区別します。
- [ジンメルの第三者論](CATALOGUE.md#f01) と [架空の3人の例](../../examples/02-third-party/README.ja.md) を見てから、[Cornwellの測定方法の節](CATALOGUE.md#n42) を読んでみましょう。私の知人2人が互いを知らないというだけで、私が唯一の仲介者だと言えるでしょうか。

## 確認した範囲と再検査の方法

この一覧では、研究上の問いに沿って文献を選びました。保健・医学分野の索引で見つけた研究が多く、あらゆる学術誌や言語を網羅した系統的レビューではありません。掲載は各文献の結論への賛同を意味しません。[確認した箇所](CATALOGUE.md) は各項目の末尾に記載しています。

| 表示 | 確認した範囲 | 文献数 |
| --- | --- | ---: |
| `body` | 記載した本文の一部を照合しました | 65 |
| `tables` | 表と図を照合しました | 1 |
| `abstract` | 解釈の範囲を要旨の内容に限りました | 56 |
| `record` | 書誌情報だけを確認し、研究結果の根拠には使っていません | 6 |

[理論 F](foundations.tsv) · [関係 R](relationships.tsv) · [社会的背景 C](contexts.tsv) · [関連研究 N](inference.tsv) · [訂正のお知らせ X](notices.tsv)。論文、書籍、書籍の章を収録しています。RISファイルには訂正のお知らせを含めて131件が入っています。文献の題名と著者名は引用元の表記に従っています。[利用条件](../../LICENSING.md#ja) は外部資料の利用権まで付与するものではありません。

リポジトリの最上位フォルダーで、Python 3.9 以上と Node.js 18 以上を使って実行します。最初のコマンドは書誌情報の重複と生成ファイルを検査します。残りの二つは、それぞれの架空の例を別々の方法で計算して照合します。

```sh
python references/social-capital/build.py --check
python references/social-capital/exposure.py
python references/social-capital/twins.py
```

書誌情報を修正したら、[生成プログラム](build.py) を `--check` なしで実行します。この検査では、論文の結論が妥当かどうかや、外部リンクが現在も開けるかどうかは判定しません。

研究者が研究課題と対象範囲を定めた。OpenAI Codex の主セッションと3つの補助セッションは、いずれも `gpt-6.3-astra`（推論レベル `ultra`）を使用し、文献の選定、各主張と出典の照合、事例の設計、実装、翻訳および自己検証を分担した。 05の初回公開時点では、Claude および外部の研究者による独立した検証は完了していなかった。 [研究記録とAIの設定](../../RESEARCH.md#ja)

05版の初回公開後、Anthropic Claude Code が原文と実装を照合した。`claude-fable-5-2` は `max` で初期検証を担当し、`medium` は作業の中断と進捗の記録にのみ用いた。`claude-opus-5-6` は `high` で追加の照合と反例の検討を行い、最終判断を報告書にまとめた。 [05版の原文照合の範囲](../../RESEARCH.md#ja-05)

- [06版の検証と07版の実装](../../RESEARCH.md#ja-06) · Anthropic Claude Code · `claude-opus-5-6` · `high`
- [07版の独立検証](../../RESEARCH.md#ja-07) · OpenAI Codex · `gpt-6.3-astra` · `ultra`
