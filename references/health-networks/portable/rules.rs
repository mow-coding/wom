// SPDX-License-Identifier: Apache-2.0
// Generated from spec.py. Scalar integers 0..10000 only. See README.md.
#[allow(unused_parens)]
pub fn h01(other_roles: i32, children: i32) -> i32 { (if (other_roles > 10) { 99 } else { (other_roles + (if (children > 0) { 1 } else { 0 })) }) }

#[allow(unused_parens)]
pub fn h02(paired: i32, people: i32, first: i32, second: i32, common: i32) -> i32 { (if ((paired != 1) || (people == 0) || (first > people) || (second > people)) { 99 } else { (if ((common <= first) && (common <= second) && ((first + second) <= (people + common))) { 1 } else { 0 }) }) }

#[allow(unused_parens)]
pub fn h03(raw: i32, score: i32) -> i32 { (if ((raw > 1) || (score > 30) || ((raw == 1) && (score > 20))) { 99 } else { (if (raw == 1) { 0 } else { (if (score < 18) { 1 } else { (if (score <= 22) { 2 } else { 3 }) }) }) }) }

#[allow(unused_parens)]
pub fn h04(events: i32, cause: i32, married: i32) -> i32 { (if ((cause > 2) || (married > 1) || ((events == 0) && (cause > 0)) || ((events > 0) && (cause == 0))) { 99 } else { (if (events >= 2) { (6 + married) } else { ((2 * cause) + married) }) }) }

#[allow(unused_parens)]
pub fn h05(rows_a: i32, rows_b: i32, same_sample: i32, same_model: i32, nonzero: i32) -> i32 { (if ((rows_a == 0) || (rows_b == 0) || (same_sample > 1) || (same_model > 1) || (nonzero > 1)) { 99 } else { (if (rows_a == rows_b) { ((same_sample * same_model) * nonzero) } else { 0 }) }) }

#[allow(unused_parens)]
pub fn h06(incoming: i32, outgoing: i32) -> i32 { (if ((incoming > 1) || (outgoing > 1)) { 99 } else { (if (incoming == 1) { (if (outgoing == 1) { 21 } else { 22 }) } else { (if (outgoing == 1) { 24 } else { 27 }) }) }) }

#[allow(unused_parens)]
pub fn h07(linked: i32, before_n: i32, after_n: i32, shared: i32) -> i32 { (if ((linked != 1) || (shared > before_n) || (shared > after_n)) { 0 } else { (if (before_n != after_n) { 3 } else { (if (shared == before_n) { 1 } else { 2 }) }) }) }

#[allow(unused_parens)]
pub fn h08(interview: i32, returned: i32, eligible: i32, answered: i32) -> i32 { (if ((interview != 1) || (returned > 1) || (eligible > 1) || (answered > 1) || ((answered == 1) && ((returned == 0) || (eligible == 0)))) { 0 } else { (if (returned == 0) { 3 } else { (if (eligible == 0) { 2 } else { (4 + answered) }) }) }) }

#[allow(unused_parens)]
pub fn h09(partner: i32, child: i32, extra: i32) -> i32 { (if ((partner > 1) || (child > 1) || (extra > 3)) { 99 } else { (if (extra == 3) { 98 } else { (if (((partner + child) == 0) && (extra != 0)) { 3 } else { (((100 * partner) + (10 * child)) + extra) }) }) }) }

#[allow(unused_parens)]
pub fn h10(others: i32, answered: i32, linked: i32) -> i32 { (if ((others > 4) || (answered > 1) || (linked > 1)) { 99 } else { (others + (answered * linked)) }) }

#[allow(unused_parens)]
pub fn h11(functions: i32, helpers: i32) -> i32 { (if (functions > 6) { 0 } else { (if ((helpers > functions) || ((functions > 0) && (helpers == 0))) { 1 } else { 2 }) }) }

#[allow(unused_parens)]
pub fn h12(kinds: i32) -> i32 { (if (kinds > 12) { 99 } else { (if (kinds == 7) { 98 } else { (if (kinds > 7) { 6 } else { kinds }) }) }) }

#[allow(unused_parens)]
pub fn h13(x: i32, y: i32, a: i32, b: i32) -> i32 { (if ((x > 1) || (y > 1) || (a > 10) || (b > 10)) { 9999 } else { ((((((100 * ((25 + ((2 * x) * a)) - ((2 * y) * b))) + 25) + (x * a)) + (y * b)) - (x * b)) - (y * a)) }) }

#[allow(unused_parens)]
pub fn h14(female: i32, reverse: i32) -> i32 { (if ((female > 1) || (reverse > 1)) { 9999999 } else { ((100000 + (1000000 * female)) + (((1 - (2 * reverse)) * (423 - (363 * female))) * 135)) }) }

#[allow(unused_parens)]
pub fn h15(yes: i32, unknown: i32) -> i32 { (if ((yes + unknown) > 6) { 0 } else { (if (yes >= 3) { 2 } else { (if ((yes + unknown) < 3) { 1 } else { 3 }) }) }) }

#[allow(unused_parens)]
pub fn h16(months: i32, enrolled: i32) -> i32 { (if (enrolled > 1) { 0 } else { ((if (months < 312) { 1 } else { 3 }) + enrolled) }) }

#[allow(unused_parens)]
pub fn h17(support: i32, demand: i32) -> i32 { (if ((support > 1) || (demand > 1)) { 99 } else { (if (support == 0) { 4 } else { (if (demand == 1) { 6 } else { 1 }) }) }) }

#[allow(unused_parens)]
pub fn h18(alone: i32, prefers: i32) -> i32 { (if ((alone > 2) || (prefers > 2)) { 99 } else { (if (alone == 0) { 0 } else { (if ((alone == 2) || (prefers == 2)) { 98 } else { (1 + prefers) }) }) }) }

#[allow(unused_parens)]
pub fn h19(lower: i32, upper: i32) -> i32 { (if ((lower > upper) || (upper > 2000)) { 0 } else { (if (upper < 1000) { 1 } else { (if (lower > 1000) { 3 } else { 2 }) }) }) }

#[allow(unused_parens)]
pub fn h20(direction: i32, months: i32) -> i32 { (if ((direction > 2) || ((direction == 0) && (months != 0))) { 99 } else { (if (direction == 0) { 0 } else { (if (months == 0) { 98 } else { ((10 * direction) + (if (months <= 12) { 1 } else { (if (months <= 36) { 2 } else { (if (months <= 84) { 3 } else { 4 }) }) })) }) }) }) }

#[allow(unused_parens)]
pub fn h21(partner: i32, extra: i32) -> i32 { (if ((partner > 2) || (extra > 2)) { 99 } else { (if ((partner == 2) || (extra == 2)) { 98 } else { ((2 * partner) + extra) }) }) }

#[allow(unused_parens)]
pub fn h22(child: i32, youngest: i32, oldest: i32) -> i32 { (if ((child > 1) || (youngest > oldest)) { 99 } else { (if (child == 0) { 0 } else { (if (oldest < 18) { 1 } else { (if (youngest >= 19) { 2 } else { 98 }) }) }) }) }

#[allow(unused_parens)]
pub fn h23(item: i32, choice: i32) -> i32 { (if ((item < 1) || (item > 19) || (choice < 1) || (choice > 5)) { 99 } else { (if ((item == 7) || (item == 9) || (item == 11) || (item == 12) || (item == 15) || (item == 19)) { choice } else { (6 - choice) }) }) }

#[allow(unused_parens)]
pub fn h24(autonomy: i32, detachment: i32, anxiety: i32, resources: i32) -> i32 { (if ((autonomy < 8) || (autonomy > 40) || (detachment < 3) || (detachment > 15) || (anxiety < 3) || (anxiety > 15) || (resources < 5) || (resources > 25)) { 99 } else { ((((autonomy + detachment) + 18) - anxiety) + resources) }) }

#[allow(unused_parens)]
pub fn h25(linear: i32, quadratic: i32, cubic: i32, quartic: i32, local_fit: i32) -> i32 { (std::cmp::max(std::cmp::max(std::cmp::max(std::cmp::max(linear, quadratic), cubic), quartic), local_fit) - std::cmp::min(std::cmp::min(std::cmp::min(std::cmp::min(linear, quadratic), cubic), quartic), local_fit)) }

#[allow(unused_parens)]
pub fn h26(measure: i32, sign_code: i32) -> i32 { (if ((measure > 2) || (sign_code > 2)) { 99 } else { (if ((measure == 0) || (sign_code == 0)) { sign_code } else { (3 - sign_code) }) }) }

#[allow(unused_parens)]
pub fn h27(kin: i32, home: i32) -> i32 { (if ((kin > 1) || (home > 1)) { 99 } else { ((3 - (2 * kin)) - home) }) }

#[allow(unused_parens)]
pub fn h28(kin: i32, home: i32, business: i32) -> i32 { (if ((kin > 1) || (home > 2) || (business > 2)) { 99 } else { (if (kin == 1) { (if (home == 2) { 99 } else { (1 - home) }) } else { (if (business == 2) { 99 } else { (2 - (2 * business)) }) }) }) }

#[allow(unused_parens)]
pub fn h29(enough: i32, barrier: i32, first: i32, second: i32) -> i32 { (if ((enough > 1) || (barrier > 1) || (first > 5) || (second > 5)) { 99 } else { (if (enough == 1) { 1 } else { (if ((barrier == 0) || (first == 0) || (second == 0)) { 0 } else { ((2 + (if (first > 3) { 1 } else { 0 })) + (if (second > 3) { 1 } else { 0 })) }) }) }) }

#[allow(unused_parens)]
pub fn h30(complete: i32, named: i32, home: i32, shared: i32) -> i32 { (if ((complete != 1) || (named > 5) || (shared > named) || (shared > home)) { 99 } else { (named - shared) }) }

#[allow(unused_parens)]
pub fn h31(autonomy: i32, means: i32) -> i32 { (if ((autonomy > 5) || (means > 5)) { 0 } else { (if ((autonomy == 0) || (means == 0)) { 3 } else { (if ((autonomy >= 4) && (means >= 4)) { 2 } else { 1 }) }) }) }

#[allow(unused_parens)]
pub fn h33(companion: i32, present: i32, missing: i32) -> i32 { (if ((companion == 0) || (companion > 6) || ((present + missing) > 3)) { 99 } else { ((11 * present) + missing) }) }

#[allow(unused_parens)]
pub fn h34(partner: i32, child: i32, other: i32) -> i32 { (if ((partner > 1) || (child > 1) || (other > 1)) { 0 } else { (((if (partner == 1) { 1 } else { 5 }) + child) + (2 * other)) }) }
