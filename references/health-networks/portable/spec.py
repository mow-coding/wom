# SPDX-License-Identifier: Apache-2.0
"""One integer projection per study. See README.md for units and the valid domain.
Used as a restricted expression tree, not evaluated from external text.
"""
def h01(other_roles, children):
    return 99 if other_roles > 10 else other_roles + (1 if children > 0 else 0)

def h02(paired, people, first, second, common):
    return 99 if paired != 1 or people == 0 or first > people or second > people else (1 if common <= first and common <= second and first + second <= people + common else 0)

def h03(raw, score):
    return 99 if raw > 1 or score > 30 or (raw == 1 and score > 20) else (0 if raw == 1 else (1 if score < 18 else (2 if score <= 22 else 3)))

def h04(events, cause, married):
    return 99 if cause > 2 or married > 1 or (events == 0 and cause > 0) or (events > 0 and cause == 0) else (6 + married if events >= 2 else 2 * cause + married)

def h05(rows_a, rows_b, same_sample, same_model, nonzero):
    return 99 if rows_a == 0 or rows_b == 0 or same_sample > 1 or same_model > 1 or nonzero > 1 else (same_sample * same_model * nonzero if rows_a == rows_b else 0)

def h06(incoming, outgoing):
    return 99 if incoming > 1 or outgoing > 1 else ((21 if outgoing == 1 else 22) if incoming == 1 else (24 if outgoing == 1 else 27))

def h07(linked, before_n, after_n, shared):
    return 0 if linked != 1 or shared > before_n or shared > after_n else (3 if before_n != after_n else (1 if shared == before_n else 2))

def h08(interview, returned, eligible, answered):
    return 0 if interview != 1 or returned > 1 or eligible > 1 or answered > 1 or (answered == 1 and (returned == 0 or eligible == 0)) else (3 if returned == 0 else (2 if eligible == 0 else 4 + answered))

def h09(partner, child, extra):
    return 99 if partner > 1 or child > 1 or extra > 3 else (98 if extra == 3 else (3 if partner + child == 0 and extra != 0 else 100 * partner + 10 * child + extra))

def h10(others, answered, linked):
    return 99 if others > 4 or answered > 1 or linked > 1 else others + answered * linked

def h11(functions, helpers):
    return 0 if functions > 6 else (1 if helpers > functions or (functions > 0 and helpers == 0) else 2)

def h12(kinds):
    return 99 if kinds > 12 else (98 if kinds == 7 else (6 if kinds > 7 else kinds))

def h13(x, y, a, b):
    return 9999 if x > 1 or y > 1 or a > 10 or b > 10 else 100 * (25 + 2 * x * a - 2 * y * b) + 25 + x * a + y * b - x * b - y * a

def h14(female, reverse):
    return 9999999 if female > 1 or reverse > 1 else 100000 + 1000000 * female + (1 - 2 * reverse) * (423 - 363 * female) * 135

def h15(yes, unknown):
    return 0 if yes + unknown > 6 else (2 if yes >= 3 else (1 if yes + unknown < 3 else 3))

def h16(months, enrolled):
    return 0 if enrolled > 1 else (1 if months < 312 else 3) + enrolled

def h17(support, demand):
    return 99 if support > 1 or demand > 1 else (4 if support == 0 else (6 if demand == 1 else 1))

def h18(alone, prefers):
    return 99 if alone > 2 or prefers > 2 else (0 if alone == 0 else (98 if alone == 2 or prefers == 2 else 1 + prefers))

def h19(lower, upper):
    return 0 if lower > upper or upper > 2000 else (1 if upper < 1000 else (3 if lower > 1000 else 2))

def h20(direction, months):
    return 99 if direction > 2 or (direction == 0 and months != 0) else (0 if direction == 0 else (98 if months == 0 else 10 * direction + (1 if months <= 12 else (2 if months <= 36 else (3 if months <= 84 else 4)))))

def h21(partner, extra):
    return 99 if partner > 2 or extra > 2 else (98 if partner == 2 or extra == 2 else 2 * partner + extra)

def h22(child, youngest, oldest):
    return 99 if child > 1 or youngest > oldest else (0 if child == 0 else (1 if oldest < 18 else (2 if youngest >= 19 else 98)))

def h23(item, choice):
    return 99 if item < 1 or item > 19 or choice < 1 or choice > 5 else (choice if item == 7 or item == 9 or item == 11 or item == 12 or item == 15 or item == 19 else 6 - choice)

def h24(autonomy, detachment, anxiety, resources):
    return 99 if autonomy < 8 or autonomy > 40 or detachment < 3 or detachment > 15 or anxiety < 3 or anxiety > 15 or resources < 5 or resources > 25 else autonomy + detachment + 18 - anxiety + resources

def h25(linear, quadratic, cubic, quartic, local_fit):
    return maximum(linear,quadratic,cubic,quartic,local_fit) - minimum(linear,quadratic,cubic,quartic,local_fit)

def h26(measure, sign_code):
    return 99 if measure > 2 or sign_code > 2 else (sign_code if measure == 0 or sign_code == 0 else 3 - sign_code)

def h27(kin, home):
    return 99 if kin > 1 or home > 1 else 3 - 2 * kin - home

def h28(kin, home, business):
    return 99 if kin > 1 or home > 2 or business > 2 else ((99 if home == 2 else 1 - home) if kin == 1 else (99 if business == 2 else 2 - 2 * business))

def h29(enough, barrier, first, second):
    return 99 if enough > 1 or barrier > 1 or first > 5 or second > 5 else (1 if enough == 1 else (0 if barrier == 0 or first == 0 or second == 0 else 2 + (1 if first > 3 else 0) + (1 if second > 3 else 0)))

def h30(complete, named, home, shared):
    return 99 if complete != 1 or named > 5 or shared > named or shared > home else named - shared

def h31(autonomy, means):
    return 0 if autonomy > 5 or means > 5 else (3 if autonomy == 0 or means == 0 else (2 if autonomy >= 4 and means >= 4 else 1))

def h33(companion, present, missing):
    return 99 if companion == 0 or companion > 6 or present + missing > 3 else 11 * present + missing

def h34(partner, child, other):
    return 0 if partner > 1 or child > 1 or other > 1 else (1 if partner == 1 else 5) + child + 2 * other

maximum = max
minimum = min
