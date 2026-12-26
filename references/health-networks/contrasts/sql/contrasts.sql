-- SPDX-License-Identifier: Apache-2.0
-- Input contracts and views for six contrasts. No ATTACH, disk writes or extensions.
-- H28. Four signed differences in hundredths of a point.
CREATE TABLE gaps (
  outcome TEXT, indicator TEXT, sex TEXT CHECK (sex IN ('M','F')),
  pre INTEGER NOT NULL, post INTEGER NOT NULL, unexposed INTEGER NOT NULL, exposed INTEGER NOT NULL,
  PRIMARY KEY (outcome,indicator,sex),
  CHECK (post-pre=exposed-unexposed),
  CHECK (max(0,pre,unexposed,pre+exposed)-min(0,pre,unexposed,pre+exposed)<=1000)
) STRICT;
CREATE VIEW gap_contrasts AS
WITH g AS (
  SELECT * FROM gaps
  UNION ALL
  SELECT outcome,indicator,'paired',avg(pre),avg(post),avg(unexposed),avg(exposed)
  FROM gaps GROUP BY outcome,indicator HAVING count(*)=2
)
SELECT *,
       (abs(pre)+abs(post)-abs(unexposed)-abs(exposed))/2.0 AS margin,
       min(abs(pre),abs(post))>max(abs(unexposed),abs(exposed)) AS every_pair
FROM g;

-- H29. Preserve unknowns, including a known rested response with missing capacity.
CREATE TABLE responses (
  id INTEGER PRIMARY KEY, rested INTEGER CHECK (rested IN (0,1)),
  reason INTEGER CHECK (reason IN (0,1)),
  a INTEGER CHECK (a BETWEEN 1 AND 5), b INTEGER CHECK (b BETWEEN 1 AND 5),
  weight INTEGER NOT NULL CHECK(weight>=0)
) STRICT;
CREATE VIEW classified AS
WITH scores AS (SELECT *, (a<=3)+(b<=3) AS capacity FROM responses)
SELECT id,weight,capacity,
       CASE WHEN rested=1 THEN 'rested'
            WHEN rested=0 AND reason=1 THEN
              CASE capacity WHEN 0 THEN 'risk' WHEN 1 THEN 'border' WHEN 2 THEN 'insufficient' END
       END AS label
FROM scores;
CREATE TABLE averages (
  outcome TEXT PRIMARY KEY, low_rest INTEGER NOT NULL, low_risk INTEGER NOT NULL,
  high_rest INTEGER NOT NULL, high_risk INTEGER NOT NULL, overall INTEGER NOT NULL,
  CHECK (min(low_rest,low_risk,high_rest,high_risk,overall)>=0
     AND max(low_rest,low_risk,high_rest,high_risk,overall)<=100)
) STRICT;
CREATE VIEW strata AS SELECT outcome, low_rest-overall AS low_vs_all, high_risk-overall AS high_vs_all,
  high_risk-low_rest AS cross_gap, high_rest-low_rest AS rested_gap, high_risk-low_risk AS risk_gap
FROM averages;
CREATE TABLE prevalence (
  id INTEGER PRIMARY KEY CHECK(id=1), low INTEGER NOT NULL CHECK(low BETWEEN 0 AND 1000),
  high INTEGER NOT NULL CHECK(high BETWEEN 0 AND 1000)
) STRICT;
CREATE VIEW risk_difference AS SELECT low-high AS tenths_pp FROM prevalence;

-- H15. Each site is one observation. Park participants are incomplete in the printed table.
CREATE TABLE locations (
  id INTEGER PRIMARY KEY CHECK(id BETWEEN 1 AND 26),
  place TEXT NOT NULL CHECK(place IN ('park','high','center','street')),
  participants INTEGER CHECK(participants BETWEEN 1 AND 50),
  types INTEGER NOT NULL CHECK(types BETWEEN 0 AND 6)
) STRICT;
CREATE VIEW site_comparison AS
WITH modes(merged) AS (VALUES (0),(1)),
grouped AS (
  SELECT merged,CASE WHEN merged AND place='center' THEN 'high' ELSE place END AS area,
         types,participants FROM locations CROSS JOIN modes
)
SELECT merged,area,count(*) AS sites,sum(types) AS type_total,avg(types) AS mean_types,
       sum(types>=3) AS strong_sites,coalesce(sum(participants),0) AS n_known,
       count(*)-count(participants) AS n_missing,
       CASE WHEN count(participants)=count(*) THEN avg(participants)
            WHEN merged AND area='park' AND count(*)=11 AND count(participants)=10
                 AND sum(participants)=14 THEN 15.0/count(*) END AS mean_participants
FROM grouped GROUP BY merged,area;

-- H26. Table 5 vs Table 8. Units are 1/10000 of the respective coefficients.
CREATE TABLE retirement (
  model TEXT, category TEXT, exercise INTEGER NOT NULL, depression INTEGER NOT NULL,
  worse_health INTEGER NOT NULL, PRIMARY KEY(model,category)
) STRICT;
INSERT INTO retirement VALUES
 ('main_FE','nonretired',0,0,0), ('main_FE','retired',1457,4622,1525),
 ('restricted_three','worker',0,0,0), ('restricted_three','retired',1515,3513,1418),
 ('restricted_three','seeker',1063,9380,1501);
CREATE VIEW retirement_contrasts AS
WITH paired AS (
  SELECT a.model,a.category,b.category AS reference,a.exercise-b.exercise AS exercise,
         a.depression-b.depression AS depression,a.worse_health-b.worse_health AS health
  FROM retirement a JOIN retirement b ON a.model=b.model
)
SELECT *, CASE WHEN health>0 THEN 'worse' WHEN health<0 THEN 'better' ELSE 'equal' END AS health_direction
FROM paired;

-- H27. Weekly hours per parent. No assumption of matched households across years.
CREATE TABLE hours (
  id INTEGER PRIMARY KEY, f0 REAL NOT NULL,m0 REAL NOT NULL,f1 REAL NOT NULL,m1 REAL NOT NULL,
  CHECK (min(f0,m0,f1,m1)>=0 AND max(f0,m0,f1,m1)<=168)
) STRICT;
CREATE VIEW care AS SELECT id,m0-f0 AS gap0,m1-f1 AS gap1,f1-f0 AS df,m1-m0 AS dm,
 (f1-f0)/nullif(f0,0) AS growth_f,(m1-m0)/nullif(m0,0) AS growth_m,
 m0/nullif(f0,0) AS ratio0,m1/nullif(f1,0) AS ratio1 FROM hours;

-- H04. Given an already classified history, align four ORs (thousandths)
-- with separate, printed decomposition coefficients (also stored in thousandths).
CREATE TABLE odds (
  sex TEXT, history TEXT, base INTEGER NOT NULL, economic INTEGER NOT NULL,
  health INTEGER NOT NULL, combined INTEGER NOT NULL, marks TEXT,
  PRIMARY KEY(sex,history), CHECK(sex IN ('M','F')),
  CHECK((history='M' AND marks IS NULL) OR
        (history<>'M' AND marks IS NOT NULL AND marks GLOB '[0-3][0-3][0-3][0-3]'))
) STRICT;
INSERT INTO odds VALUES
 ('M','M',1000,1000,1000,1000,NULL), ('F','M',1000,1000,1000,1000,NULL),
 ('M','MDM',931,943,908,918,'0000'), ('F','MDM',1146,1160,1109,1123,'0000'),
 ('M','MWM',893,905,904,914,'0000'), ('F','MWM',1493,1489,1504,1504,'2222'),
 ('M','repeat+',929,904,861,848,'0000'), ('F','repeat+',1479,1504,1384,1411,'3322'),
 ('M','MD',1269,1102,1172,1054,'0000'), ('F','MD',1236,1026,1098,954,'0000'),
 ('M','MW',1279,1184,1203,1134,'2010'), ('F','MW',1273,1110,1224,1103,'3030'),
 ('M','repeat-',1471,1292,1297,1180,'2000'), ('F','repeat-',1261,1094,1129,1017,'2000'),
 ('M','N',1047,925,1000,903,'0000'), ('F','N',1259,1051,1105,963,'0000');
CREATE TABLE decomposition (
  sex TEXT, history TEXT, direct INTEGER, indirect INTEGER, total INTEGER, marked TEXT,
  econ_indirect INTEGER, health_indirect INTEGER,
  PRIMARY KEY (sex,history), FOREIGN KEY(sex,history) REFERENCES odds
) STRICT;
INSERT INTO decomposition VALUES
 ('M','MW',126,358,484,'011',59,429),('M','repeat-',166,538,703,'011',114,607),
 ('F','MWM',408,19,427,'101',5,47),('F','repeat+',344,232,576,'111',-2,250),
 ('F','MW',98,166,264,'011',113,143),('F','repeat-',17,258,275,'011',129,235);
CREATE VIEW adjustment AS
SELECT sex,history,base,economic,health,combined,marks,
 CASE WHEN marks IS NULL THEN 'reference'
      ELSE (CASE substr(marks,1,1) WHEN '0' THEN 'unmarked' ELSE 'marked' END)
         ||'_'||(CASE substr(marks,4,1) WHEN '0' THEN 'unmarked' ELSE 'marked' END) END AS status,
 direct,indirect,total,marked,econ_indirect,health_indirect
FROM odds LEFT JOIN decomposition USING(sex,history);
