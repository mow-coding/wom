-- SPDX-License-Identifier: Apache-2.0
-- Each fictional group includes one focal low-SES member.
-- Count only that person's friends in this group. "high" means high SES.
WITH counts(scenario, members, high_members, friends, high_friends) AS (
    VALUES
        ('quarter',         20,  5, 4, 1),
        ('half',            20, 10, 4, 1),
        ('no_high_members', 20,  0, 4, 0),
        ('no_friends',      20,  5, 0, 0),
        ('above_exposure',  20,  5, 4, 2),
        ('no_high_friends', 20,  5, 4, 0)
), shares AS (
    SELECT counts.*,
           1.0 * high_friends / NULLIF(friends, 0) AS p,
           1.0 * high_members / members AS e
    FROM counts
)
SELECT shares.*, 2 * p AS twice_p, 1 - p / NULLIF(e, 0) AS bias
FROM shares
ORDER BY scenario;
