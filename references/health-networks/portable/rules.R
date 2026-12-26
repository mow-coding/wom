# SPDX-License-Identifier: Apache-2.0
# Generated from spec.py. Scalar integers 0..10000 only. See README.md.
h01 <- function(other_roles, children) { (if ((other_roles > 10)) 99 else (other_roles + (if ((children > 0)) 1 else 0))) }

h02 <- function(paired, people, first, second, common) { (if (((paired != 1) || (people == 0) || (first > people) || (second > people))) 99 else (if (((common <= first) && (common <= second) && ((first + second) <= (people + common)))) 1 else 0)) }

h03 <- function(raw, score) { (if (((raw > 1) || (score > 30) || ((raw == 1) && (score > 20)))) 99 else (if ((raw == 1)) 0 else (if ((score < 18)) 1 else (if ((score <= 22)) 2 else 3)))) }

h04 <- function(events, cause, married) { (if (((cause > 2) || (married > 1) || ((events == 0) && (cause > 0)) || ((events > 0) && (cause == 0)))) 99 else (if ((events >= 2)) (6 + married) else ((2 * cause) + married))) }

h05 <- function(rows_a, rows_b, same_sample, same_model, nonzero) { (if (((rows_a == 0) || (rows_b == 0) || (same_sample > 1) || (same_model > 1) || (nonzero > 1))) 99 else (if ((rows_a == rows_b)) ((same_sample * same_model) * nonzero) else 0)) }

h06 <- function(incoming, outgoing) { (if (((incoming > 1) || (outgoing > 1))) 99 else (if ((incoming == 1)) (if ((outgoing == 1)) 21 else 22) else (if ((outgoing == 1)) 24 else 27))) }

h07 <- function(linked, before_n, after_n, shared) { (if (((linked != 1) || (shared > before_n) || (shared > after_n))) 0 else (if ((before_n != after_n)) 3 else (if ((shared == before_n)) 1 else 2))) }

h08 <- function(interview, returned, eligible, answered) { (if (((interview != 1) || (returned > 1) || (eligible > 1) || (answered > 1) || ((answered == 1) && ((returned == 0) || (eligible == 0))))) 0 else (if ((returned == 0)) 3 else (if ((eligible == 0)) 2 else (4 + answered)))) }

h09 <- function(partner, child, extra) { (if (((partner > 1) || (child > 1) || (extra > 3))) 99 else (if ((extra == 3)) 98 else (if ((((partner + child) == 0) && (extra != 0))) 3 else (((100 * partner) + (10 * child)) + extra)))) }

h10 <- function(others, answered, linked) { (if (((others > 4) || (answered > 1) || (linked > 1))) 99 else (others + (answered * linked))) }

h11 <- function(functions, helpers) { (if ((functions > 6)) 0 else (if (((helpers > functions) || ((functions > 0) && (helpers == 0)))) 1 else 2)) }

h12 <- function(kinds) { (if ((kinds > 12)) 99 else (if ((kinds == 7)) 98 else (if ((kinds > 7)) 6 else kinds))) }

h13 <- function(x, y, a, b) { (if (((x > 1) || (y > 1) || (a > 10) || (b > 10))) 9999 else ((((((100 * ((25 + ((2 * x) * a)) - ((2 * y) * b))) + 25) + (x * a)) + (y * b)) - (x * b)) - (y * a))) }

h14 <- function(female, reverse) { (if (((female > 1) || (reverse > 1))) 9999999 else ((100000 + (1000000 * female)) + (((1 - (2 * reverse)) * (423 - (363 * female))) * 135))) }

h15 <- function(yes, unknown) { (if (((yes + unknown) > 6)) 0 else (if ((yes >= 3)) 2 else (if (((yes + unknown) < 3)) 1 else 3))) }

h16 <- function(months, enrolled) { (if ((enrolled > 1)) 0 else ((if ((months < 312)) 1 else 3) + enrolled)) }

h17 <- function(support, demand) { (if (((support > 1) || (demand > 1))) 99 else (if ((support == 0)) 4 else (if ((demand == 1)) 6 else 1))) }

h18 <- function(alone, prefers) { (if (((alone > 2) || (prefers > 2))) 99 else (if ((alone == 0)) 0 else (if (((alone == 2) || (prefers == 2))) 98 else (1 + prefers)))) }

h19 <- function(lower, upper) { (if (((lower > upper) || (upper > 2000))) 0 else (if ((upper < 1000)) 1 else (if ((lower > 1000)) 3 else 2))) }

h20 <- function(direction, months) { (if (((direction > 2) || ((direction == 0) && (months != 0)))) 99 else (if ((direction == 0)) 0 else (if ((months == 0)) 98 else ((10 * direction) + (if ((months <= 12)) 1 else (if ((months <= 36)) 2 else (if ((months <= 84)) 3 else 4))))))) }

h21 <- function(partner, extra) { (if (((partner > 2) || (extra > 2))) 99 else (if (((partner == 2) || (extra == 2))) 98 else ((2 * partner) + extra))) }

h22 <- function(child, youngest, oldest) { (if (((child > 1) || (youngest > oldest))) 99 else (if ((child == 0)) 0 else (if ((oldest < 18)) 1 else (if ((youngest >= 19)) 2 else 98)))) }

h23 <- function(item, choice) { (if (((item < 1) || (item > 19) || (choice < 1) || (choice > 5))) 99 else (if (((item == 7) || (item == 9) || (item == 11) || (item == 12) || (item == 15) || (item == 19))) choice else (6 - choice))) }

h24 <- function(autonomy, detachment, anxiety, resources) { (if (((autonomy < 8) || (autonomy > 40) || (detachment < 3) || (detachment > 15) || (anxiety < 3) || (anxiety > 15) || (resources < 5) || (resources > 25))) 99 else ((((autonomy + detachment) + 18) - anxiety) + resources)) }

h25 <- function(linear, quadratic, cubic, quartic, local_fit) { (max(linear, quadratic, cubic, quartic, local_fit) - min(linear, quadratic, cubic, quartic, local_fit)) }

h26 <- function(measure, sign_code) { (if (((measure > 2) || (sign_code > 2))) 99 else (if (((measure == 0) || (sign_code == 0))) sign_code else (3 - sign_code))) }

h27 <- function(kin, home) { (if (((kin > 1) || (home > 1))) 99 else ((3 - (2 * kin)) - home)) }

h28 <- function(kin, home, business) { (if (((kin > 1) || (home > 2) || (business > 2))) 99 else (if ((kin == 1)) (if ((home == 2)) 99 else (1 - home)) else (if ((business == 2)) 99 else (2 - (2 * business))))) }

h29 <- function(enough, barrier, first, second) { (if (((enough > 1) || (barrier > 1) || (first > 5) || (second > 5))) 99 else (if ((enough == 1)) 1 else (if (((barrier == 0) || (first == 0) || (second == 0))) 0 else ((2 + (if ((first > 3)) 1 else 0)) + (if ((second > 3)) 1 else 0))))) }

h30 <- function(complete, named, home, shared) { (if (((complete != 1) || (named > 5) || (shared > named) || (shared > home))) 99 else (named - shared)) }

h31 <- function(autonomy, means) { (if (((autonomy > 5) || (means > 5))) 0 else (if (((autonomy == 0) || (means == 0))) 3 else (if (((autonomy >= 4) && (means >= 4))) 2 else 1))) }

h33 <- function(companion, present, missing) { (if (((companion == 0) || (companion > 6) || ((present + missing) > 3))) 99 else ((11 * present) + missing)) }

h34 <- function(partner, child, other) { (if (((partner > 1) || (child > 1) || (other > 1))) 0 else (((if ((partner == 1)) 1 else 5) + child) + (2 * other))) }
