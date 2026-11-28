use std::cmp::Ordering;
use std::io::{self, BufRead, Write};

struct V<'a> { core: [&'a str; 3], pre: Vec<&'a str> }

fn digits(s: &str) -> bool { !s.is_empty() && s.bytes().all(|b| b.is_ascii_digit()) }
fn num_ok(s: &str) -> bool { digits(s) && (s == "0" || !s.starts_with('0')) }
fn ident_ok(s: &str) -> bool {
    !s.is_empty() && s.bytes().all(|b| b.is_ascii_alphanumeric() || b == b'-')
}

fn parse(s: &str) -> Option<V<'_>> {
    let (rest, build) = match s.split_once('+') { Some((r, b)) => (r, Some(b)), None => (s, None) };
    if let Some(b) = build { if !b.split('.').all(ident_ok) { return None; } }
    let (core, pre) = match rest.split_once('-') { Some((c, p)) => (c, Some(p)), None => (rest, None) };
    let parts: Vec<&str> = core.split('.').collect();
    if parts.len() != 3 || !parts.iter().all(|p| num_ok(p)) { return None; }
    let pre_v: Vec<&str> = match pre {
        Some(p) => {
            let v: Vec<&str> = p.split('.').collect();
            if !v.iter().all(|x| ident_ok(x) && (!digits(x) || num_ok(x))) { return None; }
            v
        }
        None => vec![],
    };
    Some(V { core: [parts[0], parts[1], parts[2]], pre: pre_v })
}

fn cmp_num(a: &str, b: &str) -> Ordering { a.len().cmp(&b.len()).then(a.cmp(b)) }

fn cmp_ident(a: &str, b: &str) -> Ordering {
    match (digits(a), digits(b)) {
        (true, true) => cmp_num(a, b),
        (true, false) => Ordering::Less,
        (false, true) => Ordering::Greater,
        _ => a.cmp(b),
    }
}

fn compare(a: &V, b: &V) -> Ordering {
    for i in 0..3 {
        let o = cmp_num(a.core[i], b.core[i]);
        if o != Ordering::Equal { return o; }
    }
    match (a.pre.is_empty(), b.pre.is_empty()) {
        (true, true) => return Ordering::Equal,
        (true, false) => return Ordering::Greater,
        (false, true) => return Ordering::Less,
        _ => {}
    }
    for (x, y) in a.pre.iter().zip(b.pre.iter()) {
        let o = cmp_ident(x, y);
        if o != Ordering::Equal { return o; }
    }
    a.pre.len().cmp(&b.pre.len())
}

fn main() {
    let mut out = io::stdout().lock();
    for line in io::stdin().lock().lines() {
        let line = line.unwrap();
        let p: Vec<&str> = line.split(' ').collect();
        let resp = if p.len() != 3 || p[0] != "cmp" {
            "ERR bad_request".to_string()
        } else {
            match (parse(p[1]), parse(p[2])) {
                (None, _) => "ERR invalid_a".to_string(),
                (_, None) => "ERR invalid_b".to_string(),
                (Some(a), Some(b)) => format!("OK {}", match compare(&a, &b) {
                    Ordering::Less => -1, Ordering::Equal => 0, Ordering::Greater => 1 }),
            }
        };
        writeln!(out, "{resp}").unwrap();
        out.flush().unwrap();
    }
}
