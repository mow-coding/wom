# Brokerage, mobility and health

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[← Measurement and inference in social networks](../../README.en.md)

Who is connected, and what actually passes between them? The first paragraph of each section describes the authors’ evidence and interpretation on the pages indicated. The next gives our calculation or a hypothetical case. Unless otherwise indicated, the comparisons with other studies are ours.

<a name="f15"></a>

## [F15](../../CATALOGUE.md#f15) · A brokerage opportunity and the broker’s role

Katherine Stovel · Lynette Shaw (2012) · *Brokerage* · pp. 139–158

A broker can bring people who already know each other together for a new purpose (p. 141, note 1). Figure 2 distinguishes brokerage positions by group membership and the direction of resource flows (p. 143). Once an act of catalyst brokerage is complete, that particular opportunity ends. The authors distinguish the act from the broker’s social role (pp. 145–146).

**Hypothetical cases** · M knows 4 people who have no direct ties to one another. They form 6 unconnected pairs. If M introduces 1 pair and they form a tie, 5 pairs remain unconnected. In a separate example, A sends topics X and Y to M, who passes one to B and the other to C. Later, A discusses X with B and Y with C. Depending on the assignment, 2 or 0 follow-up discussions match the referrals. Distinguishing the third-party roles in [F01](../../CATALOGUE.md#f01) requires the timing of each referral and information on any prior plans for direct contact.

<a name="c01"></a>

## [C01](../../CATALOGUE.md#c01) · Do well-connected companies draw larger audiences?

노혜령 · 황용석 (2018) · *영화 투자·배급사의 사회연결망 중심성과 흥행성과에 대한 연구* · pp. 253–292

The authors linked firms that shared production personnel, using eigenvector centrality to give more weight to ties to central firms. They report a positive relationship between the previous year’s position and national admissions per release in 2007–2011 and an inverted U in 2012–2017 (pp. 264–266, 268, 276–278, Tables 6–7).

**Recalculation** · Dividing the coefficient by its standard error in Table 6, model 3 gives 2.58 ÷ 1.96 ≈ 1.316. Rounding alone cannot explain t = 2.364 in the text. We need the covariance matrix and test output for that model. As with casting in [C02](../../CATALOGUE.md#c02), firms with a strong record may have attracted skilled people first.

<a name="c02"></a>

## [C02](../../CATALOGUE.md#c02) · What does a teammate’s nomination history predict?

Gabriel Rossman · Nicole Esparza · Phillip Bonacich (2010) · *I’d Like to Thank the Academy, Team Spillovers, and Network Centrality* · pp. 31–51

Status draws on the previous 5 years of credits, with later names pointing to earlier ones. Small parts contribute to the network, but only the top 10 roles enter the nomination analysis. Both status and colleagues’ records were associated with nomination (pp. 36–39, 43, Table 3).

**Figures and assumptions** · In model 4, raise the counts of previously nominated fellow actors and writers from zero to one each and switch the director’s prior nomination indicator from no to yes. Holding other factors fixed, the log odds difference is 0.163 + 1.224 + 0.359 = 1.746, an odds ratio of about 5.73. At a hypothetical baseline probability of 1%, the odds are 1 to 99. Multiplying those odds by the odds ratio and converting back gives a probability of about 5.47%. As in [C01](../../CATALOGUE.md#c01), selection into promising projects remains possible. We need casting records.

<a name="c04"></a>

## [C04](../../CATALOGUE.md#c04) · Do students named as confidants stay enrolled longer?

이연주 · 최승원 (2021) · *대학 신입생들의 교우관계를 통한 학업유지 예측* · pp. 31–48

Students named up to 5 people in their major. The score adds up the closeness ratings received. If the event is the first interruption, Table 2’s coefficient of −0.103 implies a conditional hazard ratio of about 0.902 per extra point (pp. 36–41).

**Recalculation** · On p. 41, the authors report that 32 of the 105 students in the friendship network had taken a leave of absence. They give the proportion as 30.1%. The counts in the same sentence yield 32/105 ≈ 30.5%. The discrepancy remains unexplained. Homophily, as discussed in [R08](../../CATALOGUE.md#r08), could also generate an association between closeness and persistence if students with similar study plans become friends.

<a name="c05"></a>

## [C05](../../CATALOGUE.md#c05) · Do students turn to the same people for schoolwork and friendship problems?

김정은 · 이한주 (2021) · *중등학교 여학생들의 도움 네트워크 분석* · pp. 921–942

In one class, 26 girls named up to 5 people per question. Arrows run from the person seeking help to the person named. Central students differed by topic. Table 2 compares the top 3 ranks (pp. 926–927, 930–931).

**Hypothetical case** · With 4·3·3·2 nominations received, ranks 1·2·2·3 include four students, while 1·2·2·4 include three. We need scores by question and the rule for ties. As in [R05](../../CATALOGUE.md#r05), distinguish kinds of support. Whether anyone actually helped needs a separate question.

<a name="c06"></a>

## [C06](../../CATALOGUE.md#c06) · Do equal student inflows imply equal numbers of partner countries?

김안나 · 함자영 (2019) · *국제학생이동의 확산을 통해 본 세계 지식네트워크의 구조적 특성* · pp. 67–92

The study uses student mobility in 2016 as an indicator of knowledge exchange. The source data treat flows of fewer than 5 students as missing. To compute beta centrality, the authors code flows of fewer than 5 students as 0 and flows of at least 5 as 1 (p. 75, note 2). The degree formula on p. 75 counts countries, whereas the in-degree columns of Tables 1 and 2 report student counts. Of the 46 countries in Table 1, 4 reported only outflows (pp. 77, 79).

**Hypothetical case** · One country sends 12 students. Each of 2 others sends fewer than 5. Allowing 0–4 students in each of these cells yields 12–20 arrivals, with 1–3 countries sending at least 1 student. Exactly 1 country meets the threshold of 5. These bounds do not apply where all inflow data are missing. Totals by field of study lack countries of origin (pp. 82–83). As with access to resources in [F05](../../CATALOGUE.md#f05), actual knowledge transfer requires separate evidence.

<a name="c07"></a>

## [C07](../../CATALOGUE.md#c07) · Does a district with many arrivals gain residents?

변미리 · 민보경 · 박민진 (2019) · *서울시 1인가구의 공간분포과 주거이동 분석* · pp. 91–119

The study compared moves across Seoul district boundaries in 2015 where only the household head moved on the registration form. Gwanak and Gangnam ranked high on both inflows and outflows. Registration alone cannot establish who lived alone (pp. 98, 103–105, Table 4).

**Recalculation** · The two rankings align by district in only 6 of 25 rows. Matching by name gives Gwanak 11784 − 12397 = −613 moves. Including moves across the city boundary could change the balance. As in [C06](../../CATALOGUE.md#c06), boundaries and direction matter. Checking the reported betweenness of 194 also requires the origin–destination matrix and the rule converting flow to distance.

<a name="c09"></a>

## [C09](../../CATALOGUE.md#c09) · Whose trust is linked to whose health?

Ichiro Kawachi · Lisa F. Berkman (2000) · *Social Cohesion, Social Capital, and Health* · ch. 8, pp. 174–190

The chapter suggests local ties may reach even nonmembers through behavior, access to services and stress. While [C22](../../CATALOGUE.md#c22) compares average group memberships and mortality rates across US states, [C21](../../CATALOGUE.md#c21) links interpersonal trust across a state to an individual’s report of fair or poor health (pp. 181–184).

**Recalculation** · Compare odds ratios for medium versus high trust. The first column of Table 8-2 on p. 183 gives 1.19. The article’s Table 3, model 1 on p. 1192 gives 1.41, a difference of 0.22. Both second columns give 1.14. Rounding cannot explain the first gap. Before separating local context from resident composition, check whether populations and adjustments match.

<a name="c23"></a>

## [C23](../../CATALOGUE.md#c23) · Does no intervention imply low collective efficacy?

Robert J. Sampson (2012) · *The Theory of Collective Efficacy* · ch. 7, pp. 149–178

Sampson’s concept of collective efficacy combines mutual trust among neighbors with shared expectations of action on local problems. He explains that where there is no need to intervene, even high collective efficacy may yield no observed intervention (p. 156). He compares 343 neighborhoods using 5 items on expected intervention and 5 on cohesion and trust, and considers how violence might in turn affect expectations (pp. 155–157, 173–178).

**Figures and assumptions** · A day with no opportunity and a day with 4 missed opportunities both yield 0 interventions. The first has no defined rate. Neither measures expectations directly. The 1995 sample is 8782 on p. 156 and 8732 on p. 168, a gap of 50. The 7729 with the information required for analysis in [C08](../../CATALOGUE.md#c08) cannot resolve it. We need inclusion criteria at each stage.

<a name="c10"></a>

## [C10](../../CATALOGUE.md#c10) · Which is more closely linked to health, bonding or bridging?

D. Kim · S. V. Subramanian · I. Kawachi (2006) · *Bonding versus bridging social capital and their associations with self rated health: a multilevel analysis of 40 US communities* · pp. 116–122

For people participating at or above the national median, the authors distinguish main groups homogeneous or heterogeneous on three dimensions and incorporate other indicators. Across 40 communities the two indices correlate at −0.60, yet six exceed both medians (Table 3 and Discussion). This measures a different unit from the strength of a personal tie in [F02](../../CATALOGUE.md#f02).

**Figures and assumptions** · The difference in log odds coefficients for fair or poor health is −0.151 − (−0.053) = −0.098 (Table 5, model 2C). The standard errors for bonding and bridging are 0.035 and 0.039 respectively. Assuming a correlation of 0 between the estimators gives an absolute z of 1.87. At 0.5 it is 2.64. The community correlation cannot substitute. Testing which association is stronger requires the covariance of the estimates.

<a name="c12"></a>

## [C12](../../CATALOGUE.md#c12) · If spouses quit together, did they influence each other?

Nicholas A. Christakis · James H. Fowler (2008) · *The Collective Dynamics of Smoking in a Large Social Network* · pp. 2249–2258

The authors distinguish clustering of smokers from paired changes in smoking over 1971–2003. Accounting for previous smoking and other factors, they report a relative reduction of 67% in the likelihood of smoking associated with a spouse quitting (pp. 2251, 2255, Figure 4).

**Direction of comparison** · In the [author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC2822344/), the caption to Figure 4 describes the difference in predicted probabilities when the other person’s current smoking status changes from 1 (smoking) to 0 (not smoking). The statistical analysis section describes the reverse change, 0→1. A relative reduction of 67% for spouses (95% confidence interval, 59–73%) takes a baseline index of 100 to 33. Returning from 33 to 100 requires an increase of about 203.03%. We have not reproduced the original estimation procedure. As [N03](../../CATALOGUE.md#n03) notes, selection of similar partners and shared exposures can also produce parallel changes in behavior.

<a name="c16"></a>

## [C16](../../CATALOGUE.md#c16) · Does a smaller increase mean fewer symptoms?

Juyeon Kim · Jungtaek Lee (2024) · *Age-Specific Changes in the Effects of Social Connectedness and Loneliness on Depressive Symptoms: Evidence From the Korean Longitudinal Study of Ageing Before and During the COVID-19 Pandemic* · pp. 475–486

Contact frequency and loneliness were measured separately. In the individual fixed effects model in Table 2, the change in depressive symptoms over 2014–2020 was smaller for ages 75 and over than for the reference group aged 45–64 (pp. 477–481).

**Recalculation** · Using the printed values in Table 2, the fitted change for people aged 75 and over is 0.4819 − 0.4440 = +0.0379 points. The two standard errors are 0.0560 and 0.0859. The standard error of the sum lies between their absolute difference and their sum, 0.0299–0.1419. Thus |z| ≤ 1.27 for any admissible covariance. A two-sided test at the 5% level cannot reject the null hypothesis that the change is 0. The exact standard error still requires the covariance.

**Reference group** · The text on p. 481 describes −0.4440 as a score difference relative to people aged 45–64 in 2014. The interaction coefficient measures the difference between the two groups’ changes. The coefficient contrast for people aged 75 and over in 2020 relative to those aged 45–64 in 2014 is 0.3596 + 0.0379 = +0.3975. Missing observations across waves, as in [N26](../../CATALOGUE.md#n26), can change the composition of the sample. This comparison alone cannot identify a causal effect of the pandemic.

<a name="c15"></a>

## [C15](../../CATALOGUE.md#c15) · Do more children mean more diverse roles?

김주연 (2017) · *한국 노인의 사회적 연결망의 다양성과 인지기능* · pp. 1–24

The study considers a curved relationship between role diversity and cognition that may vary over time. There are 11 possible domains, with an observed maximum of 8 (pp. 8–11, 15–16). [R03](../../CATALOGUE.md#r03) measures how contacts differ in their attributes, a separate question.

**Hypothetical case** · Contact with 3 children living elsewhere every 2 weeks counts as 1 role. Once a month falls short for those children but qualifies for group meetings. Better cognition might help sustain multiple roles. Counts by role and coefficient covariances are needed to assess the curve. It cannot prescribe a personal target number of contacts.

<a name="c11"></a>

## [C11](../../CATALOGUE.md#c11) · Whose answers count more in an area’s average trust score?

김형용 (2010) · *지역사회 건강불평등에 대한 고찰 — 사회자본 맥락효과에 대한 해석* · pp. 59–92

The study covers 1542 people in 57 localities. The abstract reports that of area poverty, trust and networks, only trust remained associated with health after adjustment for personal characteristics. A person’s average requires answers to at least 3 of 5 trust items (pp. 71–73).

**Figures and assumptions** · Suppose one person answers three items with 1 and another answers five with 4. Weighting people equally gives 2.5, pooling answers gives 2.875. On pp. 79–80, exp(−3.830 + 1.894) gives about 0.144. Substituting the constant −3.470 from Table 4, model 4 yields the reported 0.207. We need the actual thresholds and weights. Residential selection could also explain the association, as in [C09](../../CATALOGUE.md#c09).

### [Run the main calculations](../calculations/check.py)

Look up a reference ID in each implementation to compare the calculations.

- F15 C01 C02 C04 C05 C06 C07 · [Python](../calculations/applications/check.py) · [JavaScript](../calculations/applications/claims.mjs)
- C09 C23 C10 C12 C16 C15 C11 · [Python](../calculations/health/check.py) · [JavaScript](../calculations/health/claims.mjs)

---

The models were not refitted to the original data.

[OpenAI Codex · `gpt-6.3-astra` · `ultra` · Review scope and AI contributions](../../../../RESEARCH.md#en)

[Review stages for revision 05 as a whole](../../../../RESEARCH.md#en-05) · Anthropic Claude Code · `claude-fable-5-2` · `max` (initial comparison), `medium` (stopping work and recording progress) · `claude-opus-5-6` · `high` (further comparisons and final assessment)
