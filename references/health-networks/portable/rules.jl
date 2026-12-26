# SPDX-License-Identifier: Apache-2.0
# Generated from spec.py. Scalar integers 0..10000 only. See README.md.
h01(other_roles, children) = ((other_roles > 10) ? 99 : (other_roles + ((children > 0) ? 1 : 0)))

h02(paired, people, first, second, common) = (((paired != 1) || (people == 0) || (first > people) || (second > people)) ? 99 : (((common <= first) && (common <= second) && ((first + second) <= (people + common))) ? 1 : 0))

h03(raw, score) = (((raw > 1) || (score > 30) || ((raw == 1) && (score > 20))) ? 99 : ((raw == 1) ? 0 : ((score < 18) ? 1 : ((score <= 22) ? 2 : 3))))

h04(events, cause, married) = (((cause > 2) || (married > 1) || ((events == 0) && (cause > 0)) || ((events > 0) && (cause == 0))) ? 99 : ((events >= 2) ? (6 + married) : ((2 * cause) + married)))

h05(rows_a, rows_b, same_sample, same_model, nonzero) = (((rows_a == 0) || (rows_b == 0) || (same_sample > 1) || (same_model > 1) || (nonzero > 1)) ? 99 : ((rows_a == rows_b) ? ((same_sample * same_model) * nonzero) : 0))

h06(incoming, outgoing) = (((incoming > 1) || (outgoing > 1)) ? 99 : ((incoming == 1) ? ((outgoing == 1) ? 21 : 22) : ((outgoing == 1) ? 24 : 27)))

h07(linked, before_n, after_n, shared) = (((linked != 1) || (shared > before_n) || (shared > after_n)) ? 0 : ((before_n != after_n) ? 3 : ((shared == before_n) ? 1 : 2)))

h08(interview, returned, eligible, answered) = (((interview != 1) || (returned > 1) || (eligible > 1) || (answered > 1) || ((answered == 1) && ((returned == 0) || (eligible == 0)))) ? 0 : ((returned == 0) ? 3 : ((eligible == 0) ? 2 : (4 + answered))))

h09(partner, child, extra) = (((partner > 1) || (child > 1) || (extra > 3)) ? 99 : ((extra == 3) ? 98 : ((((partner + child) == 0) && (extra != 0)) ? 3 : (((100 * partner) + (10 * child)) + extra))))

h10(others, answered, linked) = (((others > 4) || (answered > 1) || (linked > 1)) ? 99 : (others + (answered * linked)))

h11(functions, helpers) = ((functions > 6) ? 0 : (((helpers > functions) || ((functions > 0) && (helpers == 0))) ? 1 : 2))

h12(kinds) = ((kinds > 12) ? 99 : ((kinds == 7) ? 98 : ((kinds > 7) ? 6 : kinds)))

h13(x, y, a, b) = (((x > 1) || (y > 1) || (a > 10) || (b > 10)) ? 9999 : ((((((100 * ((25 + ((2 * x) * a)) - ((2 * y) * b))) + 25) + (x * a)) + (y * b)) - (x * b)) - (y * a)))

h14(female, reverse) = (((female > 1) || (reverse > 1)) ? 9999999 : ((100000 + (1000000 * female)) + (((1 - (2 * reverse)) * (423 - (363 * female))) * 135)))

h15(yes, unknown) = (((yes + unknown) > 6) ? 0 : ((yes >= 3) ? 2 : (((yes + unknown) < 3) ? 1 : 3)))

h16(months, enrolled) = ((enrolled > 1) ? 0 : (((months < 312) ? 1 : 3) + enrolled))

h17(support, demand) = (((support > 1) || (demand > 1)) ? 99 : ((support == 0) ? 4 : ((demand == 1) ? 6 : 1)))

h18(alone, prefers) = (((alone > 2) || (prefers > 2)) ? 99 : ((alone == 0) ? 0 : (((alone == 2) || (prefers == 2)) ? 98 : (1 + prefers))))

h19(lower, upper) = (((lower > upper) || (upper > 2000)) ? 0 : ((upper < 1000) ? 1 : ((lower > 1000) ? 3 : 2)))

h20(direction, months) = (((direction > 2) || ((direction == 0) && (months != 0))) ? 99 : ((direction == 0) ? 0 : ((months == 0) ? 98 : ((10 * direction) + ((months <= 12) ? 1 : ((months <= 36) ? 2 : ((months <= 84) ? 3 : 4)))))))

h21(partner, extra) = (((partner > 2) || (extra > 2)) ? 99 : (((partner == 2) || (extra == 2)) ? 98 : ((2 * partner) + extra)))

h22(child, youngest, oldest) = (((child > 1) || (youngest > oldest)) ? 99 : ((child == 0) ? 0 : ((oldest < 18) ? 1 : ((youngest >= 19) ? 2 : 98))))

h23(item, choice) = (((item < 1) || (item > 19) || (choice < 1) || (choice > 5)) ? 99 : (((item == 7) || (item == 9) || (item == 11) || (item == 12) || (item == 15) || (item == 19)) ? choice : (6 - choice)))

h24(autonomy, detachment, anxiety, resources) = (((autonomy < 8) || (autonomy > 40) || (detachment < 3) || (detachment > 15) || (anxiety < 3) || (anxiety > 15) || (resources < 5) || (resources > 25)) ? 99 : ((((autonomy + detachment) + 18) - anxiety) + resources))

h25(linear, quadratic, cubic, quartic, local_fit) = (max(linear, quadratic, cubic, quartic, local_fit) - min(linear, quadratic, cubic, quartic, local_fit))

h26(measure, sign_code) = (((measure > 2) || (sign_code > 2)) ? 99 : (((measure == 0) || (sign_code == 0)) ? sign_code : (3 - sign_code)))

h27(kin, home) = (((kin > 1) || (home > 1)) ? 99 : ((3 - (2 * kin)) - home))

h28(kin, home, business) = (((kin > 1) || (home > 2) || (business > 2)) ? 99 : ((kin == 1) ? ((home == 2) ? 99 : (1 - home)) : ((business == 2) ? 99 : (2 - (2 * business)))))

h29(enough, barrier, first, second) = (((enough > 1) || (barrier > 1) || (first > 5) || (second > 5)) ? 99 : ((enough == 1) ? 1 : (((barrier == 0) || (first == 0) || (second == 0)) ? 0 : ((2 + ((first > 3) ? 1 : 0)) + ((second > 3) ? 1 : 0)))))

h30(complete, named, home, shared) = (((complete != 1) || (named > 5) || (shared > named) || (shared > home)) ? 99 : (named - shared))

h31(autonomy, means) = (((autonomy > 5) || (means > 5)) ? 0 : (((autonomy == 0) || (means == 0)) ? 3 : (((autonomy >= 4) && (means >= 4)) ? 2 : 1)))

h33(companion, present, missing) = (((companion == 0) || (companion > 6) || ((present + missing) > 3)) ? 99 : ((11 * present) + missing))

h34(partner, child, other) = (((partner > 1) || (child > 1) || (other > 1)) ? 0 : ((((partner == 1) ? 1 : 5) + child) + (2 * other)))
