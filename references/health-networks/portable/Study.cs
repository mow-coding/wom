// SPDX-License-Identifier: Apache-2.0
// Generated from spec.py. Scalar integers 0..10000 only. See README.md.
public static class Study {
    public static int h01(int other_roles, int children) { return ((other_roles > 10) ? 99 : (other_roles + ((children > 0) ? 1 : 0))); }

    public static int h02(int paired, int people, int first, int second, int common) { return (((paired != 1) || (people == 0) || (first > people) || (second > people)) ? 99 : (((common <= first) && (common <= second) && ((first + second) <= (people + common))) ? 1 : 0)); }

    public static int h03(int raw, int score) { return (((raw > 1) || (score > 30) || ((raw == 1) && (score > 20))) ? 99 : ((raw == 1) ? 0 : ((score < 18) ? 1 : ((score <= 22) ? 2 : 3)))); }

    public static int h04(int events, int cause, int married) { return (((cause > 2) || (married > 1) || ((events == 0) && (cause > 0)) || ((events > 0) && (cause == 0))) ? 99 : ((events >= 2) ? (6 + married) : ((2 * cause) + married))); }

    public static int h05(int rows_a, int rows_b, int same_sample, int same_model, int nonzero) { return (((rows_a == 0) || (rows_b == 0) || (same_sample > 1) || (same_model > 1) || (nonzero > 1)) ? 99 : ((rows_a == rows_b) ? ((same_sample * same_model) * nonzero) : 0)); }

    public static int h06(int incoming, int outgoing) { return (((incoming > 1) || (outgoing > 1)) ? 99 : ((incoming == 1) ? ((outgoing == 1) ? 21 : 22) : ((outgoing == 1) ? 24 : 27))); }

    public static int h07(int linked, int before_n, int after_n, int shared) { return (((linked != 1) || (shared > before_n) || (shared > after_n)) ? 0 : ((before_n != after_n) ? 3 : ((shared == before_n) ? 1 : 2))); }

    public static int h08(int interview, int returned, int eligible, int answered) { return (((interview != 1) || (returned > 1) || (eligible > 1) || (answered > 1) || ((answered == 1) && ((returned == 0) || (eligible == 0)))) ? 0 : ((returned == 0) ? 3 : ((eligible == 0) ? 2 : (4 + answered)))); }

    public static int h09(int partner, int child, int extra) { return (((partner > 1) || (child > 1) || (extra > 3)) ? 99 : ((extra == 3) ? 98 : ((((partner + child) == 0) && (extra != 0)) ? 3 : (((100 * partner) + (10 * child)) + extra)))); }

    public static int h10(int others, int answered, int linked) { return (((others > 4) || (answered > 1) || (linked > 1)) ? 99 : (others + (answered * linked))); }

    public static int h11(int functions, int helpers) { return ((functions > 6) ? 0 : (((helpers > functions) || ((functions > 0) && (helpers == 0))) ? 1 : 2)); }

    public static int h12(int kinds) { return ((kinds > 12) ? 99 : ((kinds == 7) ? 98 : ((kinds > 7) ? 6 : kinds))); }

    public static int h13(int x, int y, int a, int b) { return (((x > 1) || (y > 1) || (a > 10) || (b > 10)) ? 9999 : ((((((100 * ((25 + ((2 * x) * a)) - ((2 * y) * b))) + 25) + (x * a)) + (y * b)) - (x * b)) - (y * a))); }

    public static int h14(int female, int reverse) { return (((female > 1) || (reverse > 1)) ? 9999999 : ((100000 + (1000000 * female)) + (((1 - (2 * reverse)) * (423 - (363 * female))) * 135))); }

    public static int h15(int yes, int unknown) { return (((yes + unknown) > 6) ? 0 : ((yes >= 3) ? 2 : (((yes + unknown) < 3) ? 1 : 3))); }

    public static int h16(int months, int enrolled) { return ((enrolled > 1) ? 0 : (((months < 312) ? 1 : 3) + enrolled)); }

    public static int h17(int support, int demand) { return (((support > 1) || (demand > 1)) ? 99 : ((support == 0) ? 4 : ((demand == 1) ? 6 : 1))); }

    public static int h18(int alone, int prefers) { return (((alone > 2) || (prefers > 2)) ? 99 : ((alone == 0) ? 0 : (((alone == 2) || (prefers == 2)) ? 98 : (1 + prefers)))); }

    public static int h19(int lower, int upper) { return (((lower > upper) || (upper > 2000)) ? 0 : ((upper < 1000) ? 1 : ((lower > 1000) ? 3 : 2))); }

    public static int h20(int direction, int months) { return (((direction > 2) || ((direction == 0) && (months != 0))) ? 99 : ((direction == 0) ? 0 : ((months == 0) ? 98 : ((10 * direction) + ((months <= 12) ? 1 : ((months <= 36) ? 2 : ((months <= 84) ? 3 : 4))))))); }

    public static int h21(int partner, int extra) { return (((partner > 2) || (extra > 2)) ? 99 : (((partner == 2) || (extra == 2)) ? 98 : ((2 * partner) + extra))); }

    public static int h22(int child, int youngest, int oldest) { return (((child > 1) || (youngest > oldest)) ? 99 : ((child == 0) ? 0 : ((oldest < 18) ? 1 : ((youngest >= 19) ? 2 : 98)))); }

    public static int h23(int item, int choice) { return (((item < 1) || (item > 19) || (choice < 1) || (choice > 5)) ? 99 : (((item == 7) || (item == 9) || (item == 11) || (item == 12) || (item == 15) || (item == 19)) ? choice : (6 - choice))); }

    public static int h24(int autonomy, int detachment, int anxiety, int resources) { return (((autonomy < 8) || (autonomy > 40) || (detachment < 3) || (detachment > 15) || (anxiety < 3) || (anxiety > 15) || (resources < 5) || (resources > 25)) ? 99 : ((((autonomy + detachment) + 18) - anxiety) + resources)); }

    public static int h25(int linear, int quadratic, int cubic, int quartic, int local_fit) { return (System.Math.Max(System.Math.Max(System.Math.Max(System.Math.Max(linear, quadratic), cubic), quartic), local_fit) - System.Math.Min(System.Math.Min(System.Math.Min(System.Math.Min(linear, quadratic), cubic), quartic), local_fit)); }

    public static int h26(int measure, int sign_code) { return (((measure > 2) || (sign_code > 2)) ? 99 : (((measure == 0) || (sign_code == 0)) ? sign_code : (3 - sign_code))); }

    public static int h27(int kin, int home) { return (((kin > 1) || (home > 1)) ? 99 : ((3 - (2 * kin)) - home)); }

    public static int h28(int kin, int home, int business) { return (((kin > 1) || (home > 2) || (business > 2)) ? 99 : ((kin == 1) ? ((home == 2) ? 99 : (1 - home)) : ((business == 2) ? 99 : (2 - (2 * business))))); }

    public static int h29(int enough, int barrier, int first, int second) { return (((enough > 1) || (barrier > 1) || (first > 5) || (second > 5)) ? 99 : ((enough == 1) ? 1 : (((barrier == 0) || (first == 0) || (second == 0)) ? 0 : ((2 + ((first > 3) ? 1 : 0)) + ((second > 3) ? 1 : 0))))); }

    public static int h30(int complete, int named, int home, int shared) { return (((complete != 1) || (named > 5) || (shared > named) || (shared > home)) ? 99 : (named - shared)); }

    public static int h31(int autonomy, int means) { return (((autonomy > 5) || (means > 5)) ? 0 : (((autonomy == 0) || (means == 0)) ? 3 : (((autonomy >= 4) && (means >= 4)) ? 2 : 1))); }

    public static int h33(int companion, int present, int missing) { return (((companion == 0) || (companion > 6) || ((present + missing) > 3)) ? 99 : ((11 * present) + missing)); }

    public static int h34(int partner, int child, int other) { return (((partner > 1) || (child > 1) || (other > 1)) ? 0 : ((((partner == 1) ? 1 : 5) + child) + (2 * other))); }
}
