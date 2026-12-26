# Arguments of 28 works as rules and cases

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Arguments and executable counterexamples](../claims/README.en.md) · [TSV](items.tsv)

This folder connects 120 arguments selected from 28 core works to rules and cases. It distinguishes definitions, assumptions, empirical findings, interpretations and our own operational choices. Next to a case that shows an author's argument stands one in which a similar observation arises for another reason. Inputs are synthetic unless stated otherwise. Wherever an author gives no equation, the formula is an assumption added by this project.

## Status of the 120 arguments

| Status | Number | Meaning |
|---|---:|---|
| `new` | 84 | A rule was written for revision 07. |
| `kept` | 33 | The existing rule represents the argument correctly and stays. Checks were added. |
| `explained` | 1 | Not a matter for calculation and treated in the notes only. The people observed in R07 do not represent all poor families. |
| `held` | 2 | Judgement is on hold because the text could not be checked. These are chapter 6 of F12 and the path in C09. |

[items.tsv](items.tsv) gives pages, rule and case names for each argument. For 23 works the entire stated edition was checked. F20 was checked in a reprint, F17 in a web copy of chapter 1, F12 in chapter 1 and C12 in the author manuscript. For C09 only the bibliographic record and cited works were checked.

To follow one entry, take F17 c. Read the distinction in the [notes](#f17), then find the rule `F17.reciprocity` and the case names in `items.tsv`. Cases and expected results are in [classics.json](classics.json), and the rule is in [classics.py](classics.py) and [classics.mjs](classics.mjs). What was expected when helping and who helped later are recorded separately. If the expectation was not recorded, the answer is `unknown` even when help was returned.

<a name="f06"></a>

## [F06](../../CATALOGUE.md#f06) · Sanctioning alone or together

Coleman (1988), S102, S105–S107, S110, S116–S118

People harmed by an action can combine to sanction it if they are connected. If one of them can do so alone, closure is not needed. Obligations are worth what the other person's trustworthiness makes of them, and parents' human capital reaches a child through their relation. Adding up strength, dividing tasks, the product and the minimum are formulas of ours. The author estimated an additive model and distinguishes it from an interaction in note 4. The calculation speaks only of the possibility of a sanction.

Rules · `F06.sanction` · `F06.credit` · `F06.family` · `F06.invest`

<a name="f02"></a>

## [F02](../../CATALOGUE.md#f02) · What falls apart when only strong ties remain

Granovetter (1973), 1361–1366, 1373–1376

Without forbidden triads, a strong tie that is next to another strong tie cannot be a local bridge. The author supposes that every tie is strong or absent, and the network then splits into cliques (1373–1375). This presumes that the third tie closing each triad is strong as well. If it is weak, keeping only strong ties need not leave cliques. `structure` counts where the condition fails and the exceptions that follow, and counts again among strong ties alone. `transmission` lets every tie pass on news with the same probability and compares the loss when one tie is removed. One case shows a greater loss for weak ties. In another a strong tie is the bridge and the result reverses. In this model position determines the loss.

Rules · `F02.structure` · `F02.transmission`

Proofs · [Bridge](../ports/granovetter/src/Bridge.antt) · [Clique](../ports/granovetter/src/Clique.antt)

<a name="f08"></a>

## [F08](../../CATALOGUE.md#f08) · Peers, or what peers indicate

Burt (1997), 341–347, 355–356

The author attributes the lower value of brokerage among many peers to competition and legitimacy. The number of peers indicates both. `contingency` asks whether a difference by number of peers remains among jobs with equal competition and legitimacy. The cases include one where it disappears and one where it remains. The author measures the value of brokerage as the correlation of constraint and success within a job category, with differences in human capital held constant (355). A negative correlation is expected, and its magnitude is the value. It is not one person's gain. `brokerage` counts opportunities separately from the connections actually made.

Rules · `F08.contingency` · `F08.category` · `F08.brokerage`

<a name="f20"></a>

## [F20](../../CATALOGUE.md#f20) · Recognition, upkeep and growing returns

Bourdieu (1986, repr.), 21–24

The capital in a network can be drawn on only through people who recognise each other and keep up exchange. `network` leaves out contacts whose recognition is one-sided or whose exchange lapsed long ago. An input sets how long counts as upkeep. The author holds that the labour of sociability yields more to those who already have more. In `accumulate`, returns proportional to capital give the same labour a larger yield for those with more. Whether the gap widens also depends on the share of capital that lasts. Both equations are ours. The author gives no formula for adding capital up. Capital that a group delegates to its representative (23–24) is not covered.

Rules · `F20.network` · `F20.accumulate`

<a name="f10"></a>

## [F10](../../CATALOGUE.md#f10) · Sources, consequences and circular argument

Portes (1998), 5–9, 15–21

The ability to obtain resources, the people who give them and the resources themselves are different things. `loan` reads a loan without a possible lender as a gap in the list. If the list was declared complete, the record contradicts itself and is rejected. `motives` compares four sources with the record and keeps every possible one when information is missing. If there is both a repayment schedule and a community guarantee, the guarantee comes first. That order is our choice and is not in the text. In `hiring`, the closure that helps members excludes outsiders. `claim` rejects a definition of capital by its result. Passing its four conditions does not prove a causal effect.

Rules · `F10.loan` · `F10.motives` · `F10.hiring` · `F10.claim`

<a name="f11"></a>

## [F11](../../CATALOGUE.md#f11) · Three propositions and routes with signs

Lin (1999), 470–473, 481–482

Knowing someone of high status is not the same as using that person in a job search. `propositions` tests three propositions separately, on social resources, on original position and on the strength of ties. It also separates the use of an informal route from the status of the contact. `routes` multiplies the signs along the arrows of Figure 1. The figure gives no sizes, so no total effect is computed.

Rules · `F11.access` · `F11.routes` · `F11.propositions`

<a name="f12"></a>

## [F12](../../CATALOGUE.md#f12) · Investment and mobilization

Lin (2001), 3

Chapter 1 treats social capital as a resource invested and mobilized in expectation of a return (p. 3). `process` counts capital only when both have taken place. An absent or unobserved return does not change that. The text of chapter 6 and Table 6.1 could not be checked. The empirical comparison of accessed and mobilized capital is on hold.

Rules · `F12.process`

<a name="f17"></a>

## [F17](../../CATALOGUE.md#f17) · Who benefits, and who returns the help

Putnam (2000), ch. 1

One person's connections can also affect neighbours who have few. The private and shared parts in `spillover` are weights of ours, and the shared part can be negative. The two kinds of reciprocity that the author distinguishes lie in what a person expects when helping. Expecting a return from the person helped is specific reciprocity. Trusting that somebody will help some day is generalized reciprocity. `reciprocity` records this expectation apart from who actually helped later. In `membership`, the number of members rises and then falls when fewer join, even at a constant rate of leaving. The curve cannot identify the cause of an actual decline. The source is a web copy of chapter 1 without page numbers.

Rules · `F17.spillover` · `F17.reciprocity` · `F17.membership`

<a name="r08"></a>

## [R08](../../CATALOGUE.md#r08) · Who counts as someone one could have met

McPherson, Smith-Lovin & Cook (2001), 419, 429–438

More ties among similar people than the baseline are not evidence of preference. `baselines` evaluates the same ties against the whole population and within one unit. In this example, the excess that comes from separate units disappears against the baseline within units. In `turnover`, differences when ties form and differences when they end produce the same cross-section. `consolidation` asks whether similarity on one attribute came from another.

Rules · `R08.baselines` · `R08.turnover` · `R08.consolidation`

Proofs · [Homophily](../ports/granovetter/src/Homophily.antt)

<a name="r13"></a>

## [R13](../../CATALOGUE.md#r13) · Worldview first, or friends first

Vaisey & Lizardo (2010), 1602–1610, Tables 1–2

The authors ask about both directions. Table 1 is a Poisson model of later friends on earlier worldview, and Table 2 a multinomial logit of later worldview on earlier friends. In Table 2, none of the three behaviours of friends significantly predicted the later worldview. Denser ties among the adults around a teenager went with fewer individualist responses (1609). `second` transcribes the coefficients of Table 2, and `published` re-expresses those of Table 1 against another reference response. `forward` and `reverse` are synthetic comparisons of people with the same starting point and not the models of the article. For pairs without a published standard error of the difference, significance is left undecided.

Rules · `R13.forward` · `R13.reverse` · `R13.published` · `R13.second`

<a name="r07"></a>

## [R07](../../CATALOGUE.md#r07) · Not asking and being refused

Desmond (2012), 1306–1318, 1327–1329

When no help came from kin, the record separates having no such relative, not asking and being refused. Counting a request never made as a refusal hides why it was not made. `disposable` records newness, intimacy, time together, exchange and trust separately. A relationship that is intimate without trust stays visible. Each entry is the judgement of someone who has read the field record, and calculation cannot replace it. The author presents the case as a critical case and not as a representative sample (1327).

Rules · `R07.kin` · `R07.disposable`

<a name="r22"></a>

## [R22](../../CATALOGUE.md#r22) · Not significant and not assessed

Selden & Goodie (2017 proof), 1–2, 7–8, 16–17, Table 2

Results on personality and networks are kept apart by trait, measure and study. One study can report both a positive result and one that was not significant in the same cell (Table 2, study 4). `synthesis` distinguishes positive, negative, not significant and not assessed, and does not add studies up like votes. An answer of not assessed has meaning only when the whole table is given. `formation` separates new nominations from those that lasted. People who form more ties cannot be assumed to keep them longer.

Rules · `R22.synthesis` · `R22.formation`

<a name="r03"></a>

## [R03](../../CATALOGUE.md#r03) · Opportunity, preference and ability

Brashears, Brashears & Harder (2020), 356–359, 367–371, Table 2

Whom one can meet, whom one wants and how well one can handle relationships are compared in one design. Different outcomes have different significant predictors, and `related` transcribes the signs of Table 2. The coefficient of openness on density, −0.05 (0.007), is printed without an asterisk and is marked separately. Not knowing how contacts relate to each other is a missing answer and does not mean that they have no tie. A difference that appears before the treatment cannot be its effect. `available` takes the diversity expected from group sizes as the baseline. With the same observed diversity, members of the majority and of the minority differ from that baseline by different amounts.

Rules · `R03.together` · `R03.related` · `R03.density` · `R03.order` · `R03.available`

<a name="r05"></a>

## [R05](../../CATALOGUE.md#r05) · Strong ties, or parents and children

Wellman & Wortley (1990), 559–567, 573, 580

The synthetic cases are built so that strong ties and ties between parents and adult children go together. `explain` compares relationships that are equal on the remaining factors and separates strength, parent-child ties and being a woman. The first two are traits of the relationship and the third of the network member. `supply` multiplies the share who help by the number of ties. The kind most likely to help and the kind that supplies the most help can differ. The synthetic data do not reproduce the proportions in the article.

Rules · `R05.explain` · `R05.supply`

<a name="f15"></a>

## [F15](../../CATALOGUE.md#f15) · Being between and bringing together

Katherine Stovel & Lynette Shaw (2012), 141, 144–146, 149–154

A position between two people is not yet brokerage. `act` separates a middleman who passes something on from a catalyst who introduces the two and closes the gap. If the two became connected without a record of an introduction, the broker is not called a catalyst. The authors write that cohesive groups are wary of outsiders (144) and that visible gain invites suspicion (146). `trust` sets the two side by side. This combination is ours, and the authors do not state it as one prediction. `depend` measures how reliance weakens when there is a detour. For each pair of groups, `sides` counts exchanges through a broker and direct ties without one. Two groups joined by exchange can remain without direct ties.

Rules · `F15.act` · `F15.depend` · `F15.trust` · `F15.sides`

<a name="c01"></a>

## [C01](../../CATALOGUE.md#c01) · Are there companies beyond the peak

노혜령 · 황용석 (2018), 258–268, 272–278, 287–288

Investment and distribution companies are connected through the film workers they share. `project` builds a network from three years of films, derives eigenvector centrality and pairs it with admissions in the following year. `stages` transcribes model 3 of Tables 6 and 7. The coefficients (standard errors) of centrality and its square are 2.58 (1.96) and −1.64 (1.11) in the earlier period and 2.15 (1.22) and −2.54 (1.38) in the later one. Both later coefficients are at the level p < 0.10. The authors read this as an advantage of central companies early in the market and a burden of excessive centrality later. The later coefficients put the peak at 0.423. Two companies had a centrality above 0.423, in 12 company years. The highest centrality is 0.861 over all years and 0.750 in 2011–2016.

Rules · `C01.project` · `C01.curve` · `C01.stages`

<a name="c02"></a>

## [C02](../../CATALOGUE.md#c02) · From whom status comes

Rossman, Esparza & Bonacich (2010), 34–39, 43–47

Actors listed later in the credits are taken to defer to those listed before them. `status` also reflects the status of those who defer, so equal numbers can give different scores. `record` counts only team members nominated before that year in the same craft. `mediated` asks whether the difference by experience passes through status. `within` asks whether the same actor is nominated more often with an acclaimed team. In a model that is additive in log odds, a joint gain in probability above the sum of the separate ones does not indicate an interaction. The reading that rivalry offsets the advantage of a team rests on an online appendix that could not be checked, so it is not computed.

Rules · `C02.status` · `C02.record` · `C02.mediated` · `C02.within` · `C02.chances`

<a name="c04"></a>

## [C04](../../CATALOGUE.md#c04) · Who says that they are close to me

이연주 · 최승원 (2021), 33–42

Being named as close and naming others run in opposite directions. `directions` counts the two sums separately. If a student did not respond, the sums received are only lower bounds. In the article, only being named as close was significantly related to interrupting one's studies (Table 2, coefficient −0.103, p 0.025). Naming others as close (p 0.075), being named for advice (0.052) and naming others for it (0.141), the closeness (0.400) and readiness to consult (0.777) that one reports, and the frequency of conversations (0.526) and meetings (0.966) were not significant. `foretell` transcribes these results of Tables 2–4.

Rules · `C04.directions` · `C04.foretell`

<a name="c05"></a>

## [C05](../../CATALOGUE.md#c05) · A different centre for each problem

김정은 · 이한주 (2021), 923–938

`waves` builds a separate directed network for each kind of problem and each wave. An arrow runs from the student who was helped to the one who helped. Over the three waves the number of ties was 46, 56 and 52 for study, 34, 25 and 24 for friends, and 48, 19 and 29 for romantic problems (Table 1). A question that nobody answered with a name differs from one that was not asked. The centre can change for one problem alone. The authors looked again at students without ties in interviews (935, 937). `alone` separates students who had no problem from those who had one but no tie in the network of this class. Whether they had help from outside is unknown.

Rules · `C05.waves` · `C05.alone`

<a name="c06"></a>

## [C06](../../CATALOGUE.md#c06) · Numbers and position

김안나 · 함자영 (2019), 73–79

The number of students who moved, the number of countries connected and the position of neighbouring countries are different quantities. Revision 07 adds no rule. The existing [`destinations`](../claims/networks/README.en.md#c06) distinguishes direction, flows of fewer than five and countries without data. The article leaves four countries with data on departures only out of the analysis of arrivals. This rule accepts only a matrix without gaps, so such data cannot be entered as they are. New checks cover cases where numbers and connections rank countries in opposite orders, and cases that differ only in the neighbours of neighbours.

<a name="c07"></a>

## [C07](../../CATALOGUE.md#c07) · Where many live and where many move

변미리 · 민보경 · 박민진 (2019), 93, 97–115

Districts with many people living alone can differ from districts with many moves. `position` ranks districts separately by households, by arrivals and by departures of one year. `moves` looks at net moves by age. Arrivals of younger people and departures of older people can cancel out in the total. Moves within a district are left out. Reasons for moving differ by age as well. Among moves within Seoul, housing was given by 42.7% at ages 20–39, 61.3% at 40–64 and 74.9% at 65 or above, and work by 31.3%, 19.7% and 4.9% (Table 6). Reported moves do not show every actual living arrangement.

Rules · `C07.moves` · `C07.position`

<a name="c09"></a>

## [C09](../../CATALOGUE.md#c09) · Traits of places and traits of residents

C09 · C21, 1190 · C22, 1496

Differences in health between places can come from differences between the people who live there. `composition` looks at what remains when people with equal personal traits are compared. The remainder is a candidate for a contextual effect. It may also come from personal traits that were not measured. `pathway` uses the correlations on p. 1496 of [C22](../../CATALOGUE.md#c22), which this chapter cites, to compute a path from inequality through distrust to mortality. They relate states and cannot be applied to individuals. The text of the chapter itself could not be checked, and the judgement on this path is on hold.

Rules · `C09.composition` · `C09.pathway`

<a name="c23"></a>

## [C23](../../CATALOGUE.md#c23) · Dense ties and control

Sampson (2012), ch. 7, 150–161, 174–178

Neighbours can be densely connected without expecting each other to act. `control` compares each factor with the other held equal. Efficacy differs by task. Events are counted where they happen and not where the residents involved live. `feedback` is a linear model in which disadvantage reaches violence through efficacy and violence lowers efficacy in turn. The equation is ours, and its coefficients are inputs and not estimates from the book. In the book, earlier homicide (standardized coefficient −0.12) and concentrated disadvantage (−0.36) were negatively related to later efficacy (174–178).

Rules · `C23.control` · `C23.tasks` · `C23.places` · `C23.feedback`

<a name="c10"></a>

## [C10](../../CATALOGUE.md#c10) · Reading bonding and bridging separately

Kim, Subramanian & Kawachi (2006), Table 5

With both indices in one model, the coefficient is −0.151 for bonding (95% interval −0.220 to −0.082) and −0.053 for bridging (−0.129 to 0.023). The interval for bridging includes the value of no difference, which is 0 in log odds and 1 as an odds ratio. The association between bonding and health differs by race. In model 6 the coefficient for white respondents is −0.196, and the interaction for Black respondents is +0.296 (0.107). `race` gives the printed interaction together with the sum of the two coefficients. `levels` separates bonding in the community from one's own.

Rules · `C10.association` · `C10.race` · `C10.levels`

<a name="c12"></a>

## [C12](../../CATALOGUE.md#c12) · Quitting together or quitting after another

Christakis & Fowler (2008), 2249–2258, Table S8

`clustering` keeps the network and the number of smokers fixed and takes every reallocation of the smokers as the baseline. Selection of similar people, a shared environment and influence can all produce the same cluster. `explanations` is a minimal synthetic model in which the three part ways under different interventions. `direction` separates who named whom and when each quit. The authors regard the difference by direction as suggestive of influence. In Table S8 of the supplement, the coefficient (standard error) of the other person's current smoking is 0.51 (0.19) for a friend named by the ego, 0.66 (0.33) for mutual friends, 0.21 (0.27) for a friend who alone named the ego, and 1.19 (0.12) for a spouse. `collective` and `position` measure whether whole clusters quit and whether smokers are at the edge of the network.

Rules · `C12.clustering` · `C12.direction` · `C12.collective` · `C12.position` · `C12.explanations`

<a name="c16"></a>

## [C16](../../CATALOGUE.md#c16) · Less contact and less loneliness

Juyeon Kim & Jungtaek Lee (2024), 476–483, Table 4

Loneliness can fall while contact falls. `apart` checks both changes in the same people. If the depression score contains the item on loneliness, their correlation grows by construction, so `items` also computes it without that item. `periods` transcribes Table 4. Before and during the pandemic, the coefficient of loneliness on depressive symptoms was 0.409 and 0.705 at ages 45–64, 0.633 and 0.607 at 65–74, and 0.865 and 0.777 at 75 or above. The authors write that the link grew in the youngest group and stayed similar or fell in the others (481). When people were observed only once, `fixed` computes no slope within persons.

Rules · `C16.items` · `C16.apart` · `C16.fixed` · `C16.periods`

<a name="c15"></a>

## [C15](../../CATALOGUE.md#c15) · A new role or more people

김주연 (2017), 4–17

Three children in contact are still one role. `network` counts size and diversity separately. An account that stresses intellectual stimulation expects cognitive scores to rise when a new role is added. An account that stresses relief of stress expects a negative relation or none. `added` separates people who gained a role from those who gained only more people in the same roles. In Table 2, model 7, the number of roles with the highest score rises from 3.35 at the start to 5.76 after six years. These are predictions from printed coefficients and not a number recommended to individuals.

Rules · `C15.network` · `C15.added` · `C15.trajectory`

<a name="c11"></a>

## [C11](../../CATALOGUE.md#c11) · How a gap looks where trust is high

김형용 (2010), 61, 71–73, 79–85

The trust of a place is the average of the answers of its respondents. `pooled` also gives the average without the person concerned. `composition` asks whether places still differ once personal composition is equal. The coefficient of education × trust in Table 5 is −0.272. The author writes that education matters less where trust is high (83) and shows this as probabilities in Figure 1. `gap` expresses the same coefficients in log odds and in probability.

Rules · `C11.composition` · `C11.gap` · `C11.pooled`

## Checks

The first command compares 381 hand-written results with Python and with JavaScript, confirms the links of the 120 arguments and runs the checks for each work. The second plants 72 plausible misreadings one at a time. No external packages are required.

```sh
python -B references/social-capital/studies/arguments/check.py
python -B references/social-capital/studies/arguments/test_mutations.py
```

- [properties.py](properties.py) asks of each work, over varied inputs, what must change and what must stay the same. It is meant to notice a mistake shared by both languages and the expected results. It also covers the earlier rules.
- [constants.tsv](constants.tsv) keeps numbers printed in the works in one place and compares them with the values used in several folders. The column `read` tells whether the implementer or the reviewer read them in the text. Only rows marked both were read twice independently. Rows read by the reviewer alone are kept as a record and not used in the rules.
- [test_mutations.py](test_mutations.py) counts a planted misreading as found only when a check of that work contradicts it.

These checks cannot notice a note whose meaning has been reversed. The same implementer wrote the rules, cases and checks, so one misreading can remain in all three. The independent review of revision 07 did find such misreadings, and they were corrected.

[classics.py](classics.py) · [ties.py](ties.py) · [fields.py](fields.py) · [health.py](health.py) · [classics.mjs](classics.mjs) · [ties.mjs](ties.mjs) · [fields.mjs](fields.mjs) · [health.mjs](health.mjs)

## Implementation and review

| Revision | Role | Tool · model · reasoning effort |
|---|---|---|
| 06 | Implementation | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 06 | Review | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | Rules, cases, checks, notes, translation and self-checks | Anthropic Claude Code · `claude-opus-5-6` · `high` |
| 07 | Three independent reviews | OpenAI Codex · `gpt-6.3-astra` · `ultra` |
| 07 | Changes after the review | Anthropic Claude Code · `claude-opus-5-6` · `high` |

The same Claude reviewed the previous revision and implemented this one. Codex reviewed revision 07 three times. The first review covered all 120 entries and the others selected points.

After the third review, Opus made corrections and added the Rattle implementation of R08. On published revision `03535d7`, the lead Codex session and one supporting session checked selected calculations, documentation and the Rust-compatible code for R08. They did not recompile Rattle or repeat the full source review. [Contributions by revision](../../../../RESEARCH.md#en-07)
