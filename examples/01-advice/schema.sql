-- SPDX-License-Identifier: Apache-2.0
-- Load the entire roster before checking names or missing-value markers.
CREATE TABLE responses (
    member TEXT NOT NULL CHECK (length(member)>0 AND instr(member,char(0))=0 AND member NOT GLOB '*[^A-Za-z0-9_-]*'
                                AND upper(member) NOT IN ('NONE','UNKNOWN')),
    adviser TEXT NOT NULL CHECK (length(adviser)>0 AND instr(adviser,char(0))=0 AND adviser NOT GLOB '*[^A-Za-z0-9_-]*'),
    CHECK (member <> adviser)
);
CREATE VIEW validation AS
SELECT EXISTS(SELECT 1 FROM responses)
   AND NOT EXISTS(SELECT 1 FROM responses
                  WHERE adviser NOT IN ('NONE','UNKNOWN')
                  AND adviser NOT IN (SELECT member FROM responses))
   AND NOT EXISTS(SELECT member FROM responses GROUP BY member
                  HAVING max(adviser IN ('NONE','UNKNOWN')) AND count(DISTINCT adviser)>1)
   AS valid;
CREATE TEMP TABLE validated(valid INTEGER NOT NULL CHECK(valid=1));
