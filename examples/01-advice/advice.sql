-- SPDX-License-Identifier: Apache-2.0
-- check.py loads schema.sql and asserts validation.valid before executing this query.
WITH members AS (
    SELECT member,
           MAX(adviser = 'UNKNOWN') AS missing,
           COUNT(DISTINCT CASE WHEN adviser NOT IN ('NONE', 'UNKNOWN') THEN adviser END) AS named
    FROM responses
    GROUP BY member
),
counts AS (
    SELECT m.*,
           (SELECT COUNT(DISTINCT r.member) FROM responses r
            WHERE r.adviser = m.member) AS observed,
           (SELECT SUM(other.missing) FROM members other
            WHERE other.member <> m.member) AS possible_extra
    FROM members m
)
SELECT member, CASE WHEN missing THEN 'UNKNOWN' ELSE named END AS outgoing,
       observed AS incoming_observed,
       observed + COALESCE(possible_extra, 0) AS incoming_upper
FROM counts
ORDER BY member;
