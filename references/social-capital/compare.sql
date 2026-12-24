-- SPDX-License-Identifier: Apache-2.0
-- The first three inputs are fictional. The last consists of published counts.
-- Open triad: sender -> broker -> receiver. One group per person.
WITH label(g) AS (VALUES ('X'), ('Y'), ('Z'), (NULL)),
triples(a,b,c) AS (SELECT x.g,y.g,z.g FROM label x, label y, label z),
roles AS (
    SELECT coalesce(a,'?')||coalesce(b,'?')||coalesce(c,'?') AS pattern,
           CASE WHEN a IS NULL OR b IS NULL OR c IS NULL THEN 'unknown'
                WHEN a=b AND b=c THEN 'coordinator'
                WHEN a=b THEN 'representative'
                WHEN b=c THEN 'gatekeeper'
                WHEN a=c THEN 'itinerant'
                ELSE 'liaison' END AS role
    FROM triples
),
-- The same meeting can bring neighbours together across occupations.
pairs(area1,area2,job1,job2) AS (
    VALUES ('East','East','cook','driver'), ('West','West','artist','cook'),
           ('West','East','driver','driver')
),
-- Each arrow goes from the respondent to their choice.
votes(src,dst) AS (VALUES ('M','A'), ('M','B'), ('C','M')),
-- Candidate comparisons, with eligibility kept separate from sample sizes.
counts(place,claim,n) AS (
    VALUES ('C23.156','survey',8782), ('C23.168','survey',8732),
           ('C08.919','survey',8782), ('C08.note21','complete',7729)
)
SELECT 'F15' AS topic, pattern AS item, role AS result FROM roles
UNION ALL SELECT 'F17','same_area', AVG(area1=area2) FROM pairs
UNION ALL SELECT 'F17','different_job', AVG(job1<>job2) FROM pairs
UNION ALL SELECT 'F17','both', AVG(area1=area2 AND job1<>job2) FROM pairs
UNION ALL SELECT 'R22','M.in', COUNT(*) FROM votes WHERE dst='M'
UNION ALL SELECT 'R22','M.out', COUNT(*) FROM votes WHERE src='M'
UNION ALL SELECT 'C23',claim, MAX(n)-MIN(n) FROM counts
    GROUP BY claim HAVING COUNT(DISTINCT n)>1
ORDER BY topic, item;
