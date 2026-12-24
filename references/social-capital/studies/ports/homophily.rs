// SPDX-License-Identifier: Apache-2.0
// R08. One TSV row per case: same_pool, other_pool, same_ties, other_ties.
// Only the two-group opportunity model in ../core is represented here.
use std::io::{self, BufRead};

#[derive(Debug)]
struct Shares {
    baseline: Option<f64>,
    observed: Option<f64>,
    gap_pp: Option<f64>,
}

fn homophily([a, b, x, y]: [u64; 4]) -> Option<Shares> {
    let pool = a.checked_add(b)?;
    if pool >= 1 << 53 || x > a || y > b {
        return None;
    }
    let ties = x + y;
    // Compute the difference of fractions exactly before rounding to a float.
    let cross = i128::from(x) * i128::from(b) - i128::from(a) * i128::from(y);
    Some(Shares {
        baseline: (pool > 0).then(|| a as f64 / pool as f64),
        observed: (ties > 0).then(|| x as f64 / ties as f64),
        gap_pp: (ties > 0).then(|| (100 * cross) as f64 / (pool as f64 * ties as f64)),
    })
}

fn parse(line: &str) -> Option<Shares> {
    let values: Result<Vec<u64>, _> = line.split('\t').map(str::parse).collect();
    homophily(values.ok()?.try_into().ok()?)
}

fn main() -> io::Result<()> {
    for line in io::stdin().lock().lines() {
        if let Some(answer) = parse(&line?) {
            let columns = [answer.baseline, answer.observed, answer.gap_pp];
            let rendered = columns.map(|value| value.map_or("null".to_string(), |x| x.to_string()));
            println!("{}", rendered.join("\t"));
        } else {
            println!("invalid");
        }
    }
    Ok(())
}
