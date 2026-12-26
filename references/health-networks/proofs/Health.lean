-- SPDX-License-Identifier: Apache-2.0
-- Mathematical properties of the stated codings. No respondent data or fitted models.
prelude
import Init.Tactics

namespace Wom

inductive Answer where
  | one | two | three | four | five

def printed : Answer → Nat
  | .one => 1
  | .two => 2
  | .three => 3
  | .four => 4
  | .five => 5

def agree (x : Answer) : Nat := 6 - printed x

namespace Scale

theorem reverseTwice (x : Answer) : 6 - agree x = printed x := by
  cases x <;> rfl

-- H23 appendix positions. Each dimension is a sum, without rounding a mean.
structure Sums where
  autonomy : Nat
  detachment : Nat
  anxiety : Nat
  resources : Nat

def align (q : Nat → Answer) : Sums :=
  ⟨printed (q 7) + printed (q 19) + agree (q 8) + printed (q 9) +
     agree (q 10) + printed (q 11) + printed (q 12) + printed (q 15),
   agree (q 4) + agree (q 5) + agree (q 6),
   agree (q 1) + agree (q 2) + agree (q 3),
   agree (q 13) + agree (q 14) + agree (q 16) + agree (q 17) + agree (q 18)⟩

-- H24. The final score is this numerator divided by 19 for the same cases.
def numerator (s : Sums) : Nat :=
  s.autonomy + s.detachment + (18 - s.anxiety) + s.resources

def total (sameCases : Bool) (s : Sums) : Option Nat :=
  if sameCases then some (numerator s) else none

theorem differentCases (s : Sums) : total false s = none := rfl

theorem anxietyReversal (a b c : Answer) :
    18 - (agree a + agree b + agree c) = printed a + printed b + printed c := by
  cases a <;> cases b <;> cases c <;> rfl

-- For every assignment of the 19 answers, both scoring routes agree.
theorem separateItems (q : Nat → Answer) :
    numerator (align q) = (align q).autonomy + (align q).detachment +
      (printed (q 1) + printed (q 2) + printed (q 3)) + (align q).resources :=
  congrArg (fun a => (align q).autonomy + (align q).detachment + a + (align q).resources)
    (anxietyReversal (q 1) (q 2) (q 3))

theorem strongest : align (fun _ => .one) = ⟨16,15,15,25⟩ := rfl
theorem weakest : align (fun _ => .five) = ⟨32,3,3,5⟩ := rfl
theorem printedExtremes :
    total true (align (fun _ => .one)) = some 59 ∧
    total true (align (fun _ => .five)) = some 55 := ⟨rfl,rfl⟩

end Scale

namespace Specification

-- H25. Exact units of 0.0001 for these nonnegative table entries.
def lo (a b : Nat) : Nat := if Nat.ble a b then a else b
def hi (a b : Nat) : Nat := if Nat.ble a b then b else a

def spread (a b c d e : Nat) : Nat :=
  hi a (hi b (hi c (hi d e))) - lo a (lo b (lo c (lo d e)))

theorem quarticMatters :
    spread 79 450 1090 1252 932 = 1173 ∧
    hi 79 (hi 450 (hi 1090 932)) - lo 79 (lo 450 (lo 1090 932)) = 1011 :=
  ⟨rfl,rfl⟩

-- Strict separation even allowing half a printed unit on all three cells.
-- Lower possible numerator > upper possible denominator × upper possible ratio.
def separated (num den reported : Nat) : Prop :=
  (2 * reported + 1) * (2 * den + 1) < (2 * num - 1) * 20000

theorem noOverlap (num den reported z : Nat) (gap : separated num den reported)
    (left : (2 * num - 1) * 20000 ≤ z)
    (right : z ≤ (2 * reported + 1) * (2 * den + 1)) : False :=
  Nat.lt_irrefl _ (Nat.lt_of_le_of_lt (Nat.le_trans left right) gap)

theorem limited : separated 932 882 10272 := by
  unfold separated
  decide

theorem unrestricted : separated 196 1063 1749 := by
  unfold separated
  decide

end Specification

namespace Contact

-- H28. A single named person, after validation of name and Boolean fields.
inductive Kind where
  | kin | cohabitingKin | privateOther | workOnly

def classify (kin : Bool) (home work : Option Bool) : Option Kind :=
  if kin then
    match home with
    | none => none
    | some true => some .cohabitingKin
    | some false => some .kin
  else
    match work with
    | none => none
    | some true => some .workOnly
    | some false => some .privateOther

def merge : Kind → Kind → Option Kind
  | .kin, .kin => some .kin
  | .cohabitingKin, .cohabitingKin => some .cohabitingKin
  | .privateOther, .privateOther => some .privateOther
  | .workOnly, .workOnly => some .workOnly
  | _, _ => none

def counts : Kind → Nat × Nat
  | .kin => (1,0)
  | .privateOther => (0,1)
  | _ => (0,0)

theorem duplicate (k : Kind) : merge k k = some k := by
  cases k <;> rfl

theorem orderIndependent (a b : Kind) : merge a b = merge b a := by
  cases a <;> cases b <;> rfl

theorem conflict :
    merge .workOnly .privateOther = none ∧ merge .privateOther .workOnly = none :=
  ⟨rfl,rfl⟩

theorem nonkinNeedsWork (h : Option Bool) : classify false h none = none := rfl
theorem workExcluded (h : Option Bool) :
    classify false h (some true) = some .workOnly ∧ counts .workOnly = (0,0) :=
  ⟨rfl,rfl⟩
theorem nonresidentKin (w : Option Bool) :
    classify true (some false) w = some .kin ∧ counts .kin = (1,0) := ⟨rfl,rfl⟩
theorem residentKin (w : Option Bool) :
    classify true (some true) w = some .cohabitingKin ∧ counts .cohabitingKin = (0,0) :=
  ⟨rfl,rfl⟩

end Contact

namespace Rest

inductive Group where
  | rested | risk | border | insufficient

def enough (x : Answer) : Bool := Nat.ble (printed x) 3

-- H29: sufficient rest overrides missing or negative capacity responses.
def label : Option Bool → Option Bool → Option Bool → Option Bool → Option Group
  | some true, _, _, _ => some .rested
  | some false, some true, some false, some false => some .risk
  | some false, some true, some true, some true => some .insufficient
  | some false, some true, some _, some _ => some .border
  | _, _, _, _ => none

-- H31 web survey, A02-1 and A02-3, conditional on the same item mapping.
def webRisk (first _second third : Answer) : Bool :=
  and (not (enough first)) (not (enough third))

def isRisk : Option Group → Option Bool
  | none => none
  | some .risk => some true
  | some _ => some false

theorem neutralIncluded : enough .three = true ∧ enough .four = false := ⟨rfl,rfl⟩
theorem priority (b x y : Option Bool) : label (some true) b x y = some .rested := rfl
theorem middleIrrelevant (x y y' z : Answer) : webRisk x y z = webRisk x y' z := rfl
theorem blockedAgreement (x y z : Answer) :
    isRisk (label (some false) (some true) (some (enough x)) (some (enough z))) =
      some (webRisk x y z) := by
  cases x <;> cases z <;> rfl

theorem missingBarrier (x y : Option Bool) :
    label (some false) none x y = none := rfl

theorem notEquivalent :
    isRisk (label (some true) (some true) (some false) (some false)) = some false ∧
    webRisk .four .one .five = true := ⟨rfl,rfl⟩

theorem missingCapacity :
    label (some false) (some true) none (some false) = none ∧
    label (some true) (some true) none (some false) = some .rested := ⟨rfl,rfl⟩

-- H29 Table VII-2. Totals do not identify record-level matches to H31.
theorem counts :
    (333 + 19 + 3) + (690 + 264 + 191) = 1500 ∧ 3 + 191 = 194 := ⟨rfl,rfl⟩

end Rest
end Wom
