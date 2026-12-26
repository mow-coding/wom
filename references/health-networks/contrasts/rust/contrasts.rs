// SPDX-License-Identifier: Apache-2.0
//! Descriptive contrasts only. Rows on stdin, one result per line. "." is missing.
use std::collections::{BTreeMap, BTreeSet};
use std::io::{self, BufRead};

fn integer(s: &str, lo: i32, hi: i32) -> Option<i32> {
    s.parse::<i32>().ok().filter(|x| (lo..=hi).contains(x))
}
fn number(s: &str, lo: i32, hi: i32) -> Option<Option<i32>> {
    if s == "." {
        Some(None)
    } else {
        integer(s, lo, hi).map(Some)
    }
}
fn show<T: ToString>(n: Option<T>) -> String {
    n.map_or_else(|| ".".into(), |v| v.to_string())
}
fn ratio(n: f64, d: f64) -> String {
    show(if d == 0. { None } else { Some(n / d) })
}

// H28. The four cell offsets must fit a common 0..10 scale.
fn gaps(x: &[&str]) -> Option<String> {
    if !matches!(x.len(), 4 | 8) {
        return None;
    }
    let mut sums = [0; 4];
    for row in x.chunks_exact(4) {
        let mut v = [0; 4];
        for (i, s) in row.iter().enumerate() {
            v[i] = integer(s, -1000, 1000)?;
            sums[i] += v[i]
        }
        let [pre, post, without, with] = v;
        if pre + with != without + post {
            return None;
        }
        let cells = [0, pre, without, pre + with];
        if cells.iter().max()? - cells.iter().min()? > 1000 {
            return None;
        }
    }
    let m = sums.map(|n| n as f64 / (x.len() / 4) as f64);
    let [a, b, c, d] = m.map(f64::abs);
    Some(format!(
        "{} {} {} {} {} {}",
        m[0],
        m[1],
        m[2],
        m[3],
        (a + b - c - d) / 2.,
        u8::from(a.min(b) > c.max(d))
    ))
}

// H29. Printed low numbers indicate adequate capacity. Direct rest reports take priority.
fn rest(x: &[&str]) -> Option<String> {
    match x {
        [a, b, c, d, e, f] => {
            // Table VII-2, six cells. First row overrides the capacity split.
            let count = |n: &str| integer(n, 0, 1500);
            let rested = count(a)? + count(b)? + count(c)?;
            let groups = [rested, count(d)?, count(e)?, count(f)?];
            let total: i32 = groups.iter().sum();
            if total != 1500 {
                return None;
            }
            let tenths = groups.map(|n| (n * 1000 + total / 2) / total);
            Some(format!(
                "{} {} {} {} {} {} {} {}",
                groups[0],
                groups[1],
                groups[2],
                groups[3],
                tenths[0],
                tenths[1],
                tenths[2],
                tenths[3]
            ))
        }
        [r, b, a, c] => {
            let rested = number(r, 0, 1)?;
            let blocked = number(b, 0, 1)?;
            let capacity = number(a, 1, 5)?
                .zip(number(c, 1, 5)?)
                .map(|(l, r)| usize::from(l <= 3) + usize::from(r <= 3));
            let label = match (rested, blocked, capacity) {
                (Some(1), _, _) => "rested",
                (Some(0), Some(1), Some(k)) => ["risk", "border", "insufficient"][k],
                _ => ".",
            };
            Some(format!("{} {}", show(capacity), label))
        }
        [a, b, c, d, e] => {
            let low = integer(a, 0, 100)?;
            let risk = integer(b, 0, 100)?;
            let high = integer(c, 0, 100)?;
            let high_risk = integer(d, 0, 100)?;
            let mean = integer(e, 0, 100)?;
            Some(format!(
                "{} {} {} {} {}",
                low - mean,
                high_risk - mean,
                high_risk - low,
                high - low,
                high_risk - risk
            ))
        }
        [lo, hi] => Some((integer(lo, 0, 1000)? - integer(hi, 0, 1000)?).to_string()),
        _ => None,
    }
}

#[derive(Default)]
struct SiteGroup {
    sites: i32,
    types: i32,
    strong: i32,
    known: i32,
    blanks: i32,
}

// H15. Keep the observed count intact under both assumptions.
fn sites(x: &[&str]) -> Option<String> {
    let [mode, park, rows @ ..] = x else {
        return None;
    };
    if rows.is_empty() || rows.len() % 4 != 0 {
        return None;
    }
    let merge = integer(mode, 0, 1)? == 1;
    let park_total = number(park, 1, 50)?;
    let mut ids = BTreeSet::new();
    let mut groups: BTreeMap<&str, SiteGroup> = BTreeMap::new();
    for r in rows.chunks_exact(4) {
        if !ids.insert(integer(r[0], 1, 26)?) {
            return None;
        }
        let place = match r[1] {
            "center" if merge => "high",
            "center" | "high" | "street" | "park" => r[1],
            _ => return None,
        };
        let g = groups.entry(place).or_default();
        let k = integer(r[3], 0, 6)?;
        match number(r[2], 1, 50)? {
            Some(n) => g.known += n,
            None => g.blanks += 1,
        }
        g.types += k;
        g.sites += 1;
        g.strong += i32::from(k >= 3);
    }
    if park_total.is_some() && !groups.contains_key("park") {
        return None;
    }
    let mut out = Vec::new();
    for (area, g) in groups {
        let n = match (area, park_total) {
            ("park", Some(n)) if n < g.known + g.blanks || (g.blanks == 0 && n != g.known) => {
                return None
            }
            ("park", Some(n)) => Some(n),
            _ if g.blanks == 0 => Some(g.known),
            _ => None,
        };
        out.push(format!(
            "{} {} {} {} {} {} {} {}",
            area,
            g.sites,
            g.types,
            g.types as f64 / g.sites as f64,
            g.strong,
            g.known,
            g.blanks,
            show(n.map(|v| v as f64 / g.sites as f64))
        ));
    }
    Some(out.join(" "))
}

// H26. Positive self-rated health score change is worse on the printed 1..5 scale.
fn retirement(x: &[&str]) -> Option<String> {
    let [model, group, reference] = x else {
        return None;
    };
    let row = |key: &str| match (*model, key) {
        ("main_FE", "nonretired" | "not_retired") | ("restricted_three", "worker") => {
            Some([0, 0, 0])
        }
        ("main_FE", "retired") => Some([1457, 4622, 1525]),
        ("restricted_three", "retired") => Some([1515, 3513, 1418]),
        ("restricted_three", "seeker") => Some([1063, 9380, 1501]),
        _ => None,
    };
    let a = row(group)?;
    let b = row(reference)?;
    let health = a[2] - b[2];
    let direction = if health > 0 {
        "worse"
    } else if health < 0 {
        "better"
    } else {
        "equal"
    };
    Some(format!(
        "{} {} {} {}",
        a[0] - b[0],
        a[1] - b[1],
        health,
        direction
    ))
}

// H27. Relative and absolute differences need not go in the same direction.
fn care(x: &[&str]) -> Option<String> {
    let [f, m, g, n] = x else { return None };
    let hours = |value: &str| {
        value
            .parse::<f64>()
            .ok()
            .filter(|h| (0.0..=168.0).contains(h))
    };
    let (a, b, c, d) = (hours(f)?, hours(m)?, hours(g)?, hours(n)?);
    Some(format!(
        "{} {} {} {} {} {} {} {}",
        b - a,
        d - c,
        c - a,
        d - b,
        ratio(c - a, a),
        ratio(d - b, b),
        ratio(b, a),
        ratio(d, c)
    ))
}

// H04. Table 2 ORs, in thousandths, then Table 3 on its own scale.
// The event history is parsed before matching the published columns.
fn adjustment(x: &[&str]) -> Option<String> {
    let [sex, history] = x else { return None };
    let mut married = false;
    let mut endings = 0;
    if *history != "N" {
        for event in history.chars() {
            match (married, event) {
                (false, 'M') => married = true,
                (true, 'D' | 'W') => {
                    married = false;
                    endings += 1
                }
                _ => return None,
            }
        }
    }
    let key = if endings < 2 {
        *history
    } else if married {
        "repeat+"
    } else {
        "repeat-"
    };
    let (odds, stars) = match (*sex, key) {
        ("M" | "F", "M") => ([1000, 1000, 1000, 1000], "."),
        ("M", "MDM") => ([931, 943, 908, 918], "0000"),
        ("M", "MWM") => ([893, 905, 904, 914], "0000"),
        ("M", "repeat+") => ([929, 904, 861, 848], "0000"),
        ("M", "MD") => ([1269, 1102, 1172, 1054], "0000"),
        ("M", "MW") => ([1279, 1184, 1203, 1134], "2010"),
        ("M", "repeat-") => ([1471, 1292, 1297, 1180], "2000"),
        ("M", "N") => ([1047, 925, 1000, 903], "0000"),
        ("F", "MDM") => ([1146, 1160, 1109, 1123], "0000"),
        ("F", "MWM") => ([1493, 1489, 1504, 1504], "2222"),
        ("F", "repeat+") => ([1479, 1504, 1384, 1411], "3322"),
        ("F", "MD") => ([1236, 1026, 1098, 954], "0000"),
        ("F", "MW") => ([1273, 1110, 1224, 1103], "3030"),
        ("F", "repeat-") => ([1261, 1094, 1129, 1017], "2000"),
        ("F", "N") => ([1259, 1051, 1105, 963], "0000"),
        _ => return None,
    };
    let status = if stars == "." {
        "reference".to_string()
    } else {
        let label = |c| if c == '0' { "unmarked" } else { "marked" };
        format!(
            "{}_{}",
            label(stars.chars().next()?),
            label(stars.chars().last()?)
        )
    };
    let paths = match (*sex, key) {
        ("M", "MW") => "126 358 484 011 59 429",
        ("M", "repeat-") => "166 538 703 011 114 607",
        ("F", "MWM") => "408 19 427 101 5 47",
        ("F", "repeat+") => "344 232 576 111 -2 250",
        ("F", "MW") => "98 166 264 011 113 143",
        ("F", "repeat-") => "17 258 275 011 129 235",
        _ => ". . . . . .",
    };
    Some(format!(
        "{} {} {} {} {} {} {} {}",
        key, odds[0], odds[1], odds[2], odds[3], stars, status, paths
    ))
}

fn parse(line: &str) -> Option<String> {
    let tokens: Vec<_> = line.split_whitespace().collect();
    let (study, values) = tokens.split_first()?;
    match *study {
        "H28" => gaps(values),
        "H29" => rest(values),
        "H15" => sites(values),
        "H26" => retirement(values),
        "H27" => care(values),
        "H04" => adjustment(values),
        _ => None,
    }
}
fn main() -> io::Result<()> {
    for line in io::stdin().lock().lines() {
        println!("{}", parse(&line?).as_deref().unwrap_or("invalid"));
    }
    Ok(())
}
