-- SPDX-License-Identifier: Apache-2.0
-- Generated from spec.py. Scalar integers 0..10000 only. See README.md.
-- h01
SELECT (CASE WHEN ("other_roles" > 10) THEN 99 ELSE ("other_roles" + (CASE WHEN ("children" > 0) THEN 1 ELSE 0 END)) END) AS result FROM (SELECT :other_roles AS "other_roles", :children AS "children");

-- h02
SELECT (CASE WHEN (("paired" != 1) OR ("people" == 0) OR ("first" > "people") OR ("second" > "people")) THEN 99 ELSE (CASE WHEN (("common" <= "first") AND ("common" <= "second") AND (("first" + "second") <= ("people" + "common"))) THEN 1 ELSE 0 END) END) AS result FROM (SELECT :paired AS "paired", :people AS "people", :first AS "first", :second AS "second", :common AS "common");

-- h03
SELECT (CASE WHEN (("raw" > 1) OR ("score" > 30) OR (("raw" == 1) AND ("score" > 20))) THEN 99 ELSE (CASE WHEN ("raw" == 1) THEN 0 ELSE (CASE WHEN ("score" < 18) THEN 1 ELSE (CASE WHEN ("score" <= 22) THEN 2 ELSE 3 END) END) END) END) AS result FROM (SELECT :raw AS "raw", :score AS "score");

-- h04
SELECT (CASE WHEN (("cause" > 2) OR ("married" > 1) OR (("events" == 0) AND ("cause" > 0)) OR (("events" > 0) AND ("cause" == 0))) THEN 99 ELSE (CASE WHEN ("events" >= 2) THEN (6 + "married") ELSE ((2 * "cause") + "married") END) END) AS result FROM (SELECT :events AS "events", :cause AS "cause", :married AS "married");

-- h05
SELECT (CASE WHEN (("rows_a" == 0) OR ("rows_b" == 0) OR ("same_sample" > 1) OR ("same_model" > 1) OR ("nonzero" > 1)) THEN 99 ELSE (CASE WHEN ("rows_a" == "rows_b") THEN (("same_sample" * "same_model") * "nonzero") ELSE 0 END) END) AS result FROM (SELECT :rows_a AS "rows_a", :rows_b AS "rows_b", :same_sample AS "same_sample", :same_model AS "same_model", :nonzero AS "nonzero");

-- h06
SELECT (CASE WHEN (("incoming" > 1) OR ("outgoing" > 1)) THEN 99 ELSE (CASE WHEN ("incoming" == 1) THEN (CASE WHEN ("outgoing" == 1) THEN 21 ELSE 22 END) ELSE (CASE WHEN ("outgoing" == 1) THEN 24 ELSE 27 END) END) END) AS result FROM (SELECT :incoming AS "incoming", :outgoing AS "outgoing");

-- h07
SELECT (CASE WHEN (("linked" != 1) OR ("shared" > "before_n") OR ("shared" > "after_n")) THEN 0 ELSE (CASE WHEN ("before_n" != "after_n") THEN 3 ELSE (CASE WHEN ("shared" == "before_n") THEN 1 ELSE 2 END) END) END) AS result FROM (SELECT :linked AS "linked", :before_n AS "before_n", :after_n AS "after_n", :shared AS "shared");

-- h08
SELECT (CASE WHEN (("interview" != 1) OR ("returned" > 1) OR ("eligible" > 1) OR ("answered" > 1) OR (("answered" == 1) AND (("returned" == 0) OR ("eligible" == 0)))) THEN 0 ELSE (CASE WHEN ("returned" == 0) THEN 3 ELSE (CASE WHEN ("eligible" == 0) THEN 2 ELSE (4 + "answered") END) END) END) AS result FROM (SELECT :interview AS "interview", :returned AS "returned", :eligible AS "eligible", :answered AS "answered");

-- h09
SELECT (CASE WHEN (("partner" > 1) OR ("child" > 1) OR ("extra" > 3)) THEN 99 ELSE (CASE WHEN ("extra" == 3) THEN 98 ELSE (CASE WHEN ((("partner" + "child") == 0) AND ("extra" != 0)) THEN 3 ELSE (((100 * "partner") + (10 * "child")) + "extra") END) END) END) AS result FROM (SELECT :partner AS "partner", :child AS "child", :extra AS "extra");

-- h10
SELECT (CASE WHEN (("others" > 4) OR ("answered" > 1) OR ("linked" > 1)) THEN 99 ELSE ("others" + ("answered" * "linked")) END) AS result FROM (SELECT :others AS "others", :answered AS "answered", :linked AS "linked");

-- h11
SELECT (CASE WHEN ("functions" > 6) THEN 0 ELSE (CASE WHEN (("helpers" > "functions") OR (("functions" > 0) AND ("helpers" == 0))) THEN 1 ELSE 2 END) END) AS result FROM (SELECT :functions AS "functions", :helpers AS "helpers");

-- h12
SELECT (CASE WHEN ("kinds" > 12) THEN 99 ELSE (CASE WHEN ("kinds" == 7) THEN 98 ELSE (CASE WHEN ("kinds" > 7) THEN 6 ELSE "kinds" END) END) END) AS result FROM (SELECT :kinds AS "kinds");

-- h13
SELECT (CASE WHEN (("x" > 1) OR ("y" > 1) OR ("a" > 10) OR ("b" > 10)) THEN 9999 ELSE ((((((100 * ((25 + ((2 * "x") * "a")) - ((2 * "y") * "b"))) + 25) + ("x" * "a")) + ("y" * "b")) - ("x" * "b")) - ("y" * "a")) END) AS result FROM (SELECT :x AS "x", :y AS "y", :a AS "a", :b AS "b");

-- h14
SELECT (CASE WHEN (("female" > 1) OR ("reverse" > 1)) THEN 9999999 ELSE ((100000 + (1000000 * "female")) + (((1 - (2 * "reverse")) * (423 - (363 * "female"))) * 135)) END) AS result FROM (SELECT :female AS "female", :reverse AS "reverse");

-- h15
SELECT (CASE WHEN (("yes" + "unknown") > 6) THEN 0 ELSE (CASE WHEN ("yes" >= 3) THEN 2 ELSE (CASE WHEN (("yes" + "unknown") < 3) THEN 1 ELSE 3 END) END) END) AS result FROM (SELECT :yes AS "yes", :unknown AS "unknown");

-- h16
SELECT (CASE WHEN ("enrolled" > 1) THEN 0 ELSE ((CASE WHEN ("months" < 312) THEN 1 ELSE 3 END) + "enrolled") END) AS result FROM (SELECT :months AS "months", :enrolled AS "enrolled");

-- h17
SELECT (CASE WHEN (("support" > 1) OR ("demand" > 1)) THEN 99 ELSE (CASE WHEN ("support" == 0) THEN 4 ELSE (CASE WHEN ("demand" == 1) THEN 6 ELSE 1 END) END) END) AS result FROM (SELECT :support AS "support", :demand AS "demand");

-- h18
SELECT (CASE WHEN (("alone" > 2) OR ("prefers" > 2)) THEN 99 ELSE (CASE WHEN ("alone" == 0) THEN 0 ELSE (CASE WHEN (("alone" == 2) OR ("prefers" == 2)) THEN 98 ELSE (1 + "prefers") END) END) END) AS result FROM (SELECT :alone AS "alone", :prefers AS "prefers");

-- h19
SELECT (CASE WHEN (("lower" > "upper") OR ("upper" > 2000)) THEN 0 ELSE (CASE WHEN ("upper" < 1000) THEN 1 ELSE (CASE WHEN ("lower" > 1000) THEN 3 ELSE 2 END) END) END) AS result FROM (SELECT :lower AS "lower", :upper AS "upper");

-- h20
SELECT (CASE WHEN (("direction" > 2) OR (("direction" == 0) AND ("months" != 0))) THEN 99 ELSE (CASE WHEN ("direction" == 0) THEN 0 ELSE (CASE WHEN ("months" == 0) THEN 98 ELSE ((10 * "direction") + (CASE WHEN ("months" <= 12) THEN 1 ELSE (CASE WHEN ("months" <= 36) THEN 2 ELSE (CASE WHEN ("months" <= 84) THEN 3 ELSE 4 END) END) END)) END) END) END) AS result FROM (SELECT :direction AS "direction", :months AS "months");

-- h21
SELECT (CASE WHEN (("partner" > 2) OR ("extra" > 2)) THEN 99 ELSE (CASE WHEN (("partner" == 2) OR ("extra" == 2)) THEN 98 ELSE ((2 * "partner") + "extra") END) END) AS result FROM (SELECT :partner AS "partner", :extra AS "extra");

-- h22
SELECT (CASE WHEN (("child" > 1) OR ("youngest" > "oldest")) THEN 99 ELSE (CASE WHEN ("child" == 0) THEN 0 ELSE (CASE WHEN ("oldest" < 18) THEN 1 ELSE (CASE WHEN ("youngest" >= 19) THEN 2 ELSE 98 END) END) END) END) AS result FROM (SELECT :child AS "child", :youngest AS "youngest", :oldest AS "oldest");

-- h23
SELECT (CASE WHEN (("item" < 1) OR ("item" > 19) OR ("choice" < 1) OR ("choice" > 5)) THEN 99 ELSE (CASE WHEN (("item" == 7) OR ("item" == 9) OR ("item" == 11) OR ("item" == 12) OR ("item" == 15) OR ("item" == 19)) THEN "choice" ELSE (6 - "choice") END) END) AS result FROM (SELECT :item AS "item", :choice AS "choice");

-- h24
SELECT (CASE WHEN (("autonomy" < 8) OR ("autonomy" > 40) OR ("detachment" < 3) OR ("detachment" > 15) OR ("anxiety" < 3) OR ("anxiety" > 15) OR ("resources" < 5) OR ("resources" > 25)) THEN 99 ELSE (((("autonomy" + "detachment") + 18) - "anxiety") + "resources") END) AS result FROM (SELECT :autonomy AS "autonomy", :detachment AS "detachment", :anxiety AS "anxiety", :resources AS "resources");

-- h25
SELECT (max("linear", "quadratic", "cubic", "quartic", "local_fit") - min("linear", "quadratic", "cubic", "quartic", "local_fit")) AS result FROM (SELECT :linear AS "linear", :quadratic AS "quadratic", :cubic AS "cubic", :quartic AS "quartic", :local_fit AS "local_fit");

-- h26
SELECT (CASE WHEN (("measure" > 2) OR ("sign_code" > 2)) THEN 99 ELSE (CASE WHEN (("measure" == 0) OR ("sign_code" == 0)) THEN "sign_code" ELSE (3 - "sign_code") END) END) AS result FROM (SELECT :measure AS "measure", :sign_code AS "sign_code");

-- h27
SELECT (CASE WHEN (("kin" > 1) OR ("home" > 1)) THEN 99 ELSE ((3 - (2 * "kin")) - "home") END) AS result FROM (SELECT :kin AS "kin", :home AS "home");

-- h28
SELECT (CASE WHEN (("kin" > 1) OR ("home" > 2) OR ("business" > 2)) THEN 99 ELSE (CASE WHEN ("kin" == 1) THEN (CASE WHEN ("home" == 2) THEN 99 ELSE (1 - "home") END) ELSE (CASE WHEN ("business" == 2) THEN 99 ELSE (2 - (2 * "business")) END) END) END) AS result FROM (SELECT :kin AS "kin", :home AS "home", :business AS "business");

-- h29
SELECT (CASE WHEN (("enough" > 1) OR ("barrier" > 1) OR ("first" > 5) OR ("second" > 5)) THEN 99 ELSE (CASE WHEN ("enough" == 1) THEN 1 ELSE (CASE WHEN (("barrier" == 0) OR ("first" == 0) OR ("second" == 0)) THEN 0 ELSE ((2 + (CASE WHEN ("first" > 3) THEN 1 ELSE 0 END)) + (CASE WHEN ("second" > 3) THEN 1 ELSE 0 END)) END) END) END) AS result FROM (SELECT :enough AS "enough", :barrier AS "barrier", :first AS "first", :second AS "second");

-- h30
SELECT (CASE WHEN (("complete" != 1) OR ("named" > 5) OR ("shared" > "named") OR ("shared" > "home")) THEN 99 ELSE ("named" - "shared") END) AS result FROM (SELECT :complete AS "complete", :named AS "named", :home AS "home", :shared AS "shared");

-- h31
SELECT (CASE WHEN (("autonomy" > 5) OR ("means" > 5)) THEN 0 ELSE (CASE WHEN (("autonomy" == 0) OR ("means" == 0)) THEN 3 ELSE (CASE WHEN (("autonomy" >= 4) AND ("means" >= 4)) THEN 2 ELSE 1 END) END) END) AS result FROM (SELECT :autonomy AS "autonomy", :means AS "means");

-- h33
SELECT (CASE WHEN (("companion" == 0) OR ("companion" > 6) OR (("present" + "missing") > 3)) THEN 99 ELSE ((11 * "present") + "missing") END) AS result FROM (SELECT :companion AS "companion", :present AS "present", :missing AS "missing");

-- h34
SELECT (CASE WHEN (("partner" > 1) OR ("child" > 1) OR ("other" > 1)) THEN 0 ELSE (((CASE WHEN ("partner" == 1) THEN 1 ELSE 5 END) + "child") + (2 * "other")) END) AS result FROM (SELECT :partner AS "partner", :child AS "child", :other AS "other");
