-- SPDX-License-Identifier: Apache-2.0
-- check.py supplies cases(ab, ac, bc, report) in SQLite.
WITH routes AS (
    SELECT *,
           CASE WHEN ab THEN 'AB'
                WHEN ac AND bc THEN 'ACB'
                ELSE 'unreachable' END AS path
    FROM cases
)
SELECT ab, ac, bc, report, path,
       CASE WHEN path = 'ACB' THEN 1 ELSE 0 END AS score,
       CASE WHEN report = 'unknown' THEN 'undetermined'
            WHEN (path = 'ACB') = (report = 'yes') THEN 'agreement'
            ELSE 'counterexample' END AS verdict
FROM routes
ORDER BY ab, ac, bc, report;
