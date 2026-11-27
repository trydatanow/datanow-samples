#!/usr/bin/env python3
"""Reference reducer: parse a transcribed discharge-measurement field book and compute the
measurement under SOP HY-07 (midsection method).

    python3 /app/gauging/reduce.py BOOK.txt OUT.json
"""
import json
import math
import re
import sys

FT = 0.3048
CODES = {".2": "0.2", "0.2": "0.2", "2/10": "0.2", "20%": "0.2", "two-tenths": "0.2",
         ".6": "0.6", "0.6": "0.6", "6/10": "0.6", "60%": "0.6", "six-tenths": "0.6",
         ".8": "0.8", "0.8": "0.8", "8/10": "0.8", "80%": "0.8", "eight-tenths": "0.8"}
CODE_RE = "|".join(re.escape(c) for c in sorted(CODES, key=len, reverse=True))
NUM = r"(\d+(?:\.\d+)?)"


def load_meters(path):
    rows = {}
    with open(path) as fh:
        next(fh)
        for line in fh:
            s, _, u, n, a, b = line.strip().split(",")
            rows.setdefault(s, []).append((float(n) if n else math.inf, float(a), float(b), u))
    return rows


def point_v(meters, serial, revs, secs):
    n = revs / secs
    for n_max, a, b, u in sorted(meters[serial]):
        if n <= n_max:
            v = a + b * n
            return v * FT if u == "ft/s" else v
    raise ValueError


def parse_angle(text):
    t = text.strip().strip("()").strip()
    if not t:
        return 1.0
    m = re.fullmatch(r"(?:coef|ang coef|cos|angle coeff|cf)\s+(\d*\.\d+)", t)
    if m:
        return float(m.group(1))
    m = re.fullmatch(r"(?:angle |ang )?(\d+)(?: deg\b|\u00b0).*", t)
    if m:
        return math.cos(math.radians(int(m.group(1))))
    raise ValueError(f"angle? {text!r}")


def parse_clock(c):
    m = re.fullmatch(r"(\d{1,2}):(\d\d)(?:\s*(am|pm))?", c.strip())
    h, mi, ap = int(m.group(1)), int(m.group(2)), m.group(3)
    if ap == "pm" and h != 12:
        h += 12
    if ap == "am" and h == 12:
        h = 0
    return h * 60 + mi


class Book:
    def __init__(self, meters):
        self.meters = meters
        self.units = None
        self.meter = None
        self.spans = []
        self.verts = {}          # sta_m -> point (latest)
        self.gh = []

    def m(self, x):
        return float(x) * (FT if self.units == "ft" else 1.0)

    def add_edge(self, sta, dep, new_span=False):
        p = {"kind": "edge", "sta_m": self.m(sta), "depth_m": self.m(dep), "obs": [], "coef": 1.0}
        if new_span or not self.spans:
            self.spans.append([])
        self.spans[-1].append(p)

    def add_vertical(self, sta, dep, obs, coef, replace=False):
        key = round(self.m(sta), 6)
        p = {"kind": "vertical", "sta_m": self.m(sta), "depth_m": self.m(dep),
             "obs": [(f, r, s, self.meter) for f, r, s in obs], "coef": coef}
        if key in self.verts:
            old = self.verts[key]
            for sp in self.spans:
                for i, q in enumerate(sp):
                    if q is old:
                        sp[i] = p
        else:
            self.spans[-1].append(p)
        self.verts[key] = p


def obs_from(parts_re, text):
    return [(CODES[c], int(r), float(s)) for c, r, s in parts_re(text)]


def try_vertical(line, it):
    """Return (sta, dep, obs, coef) or None; may consume following block lines from `it`."""
    m = re.fullmatch(rf"{NUM}\s+{NUM}\s+((?:(?:{CODE_RE})\s+\d+\s+\d+\.\d\s*)+)(.*)", line)
    if m:
        obs = [(CODES[c], int(r), float(s)) for c, r, s in
               re.findall(rf"({CODE_RE})\s+(\d+)\s+(\d+\.\d)", m.group(3))]
        return m.group(1), m.group(2), obs, parse_angle(m.group(4))
    m = re.fullmatch(rf"Sta {NUM}: d={NUM}; (.*?)(?: \((.*)\))?", line)
    if m:
        obs = [(CODES[c], int(r), float(s)) for c, r, s in
               re.findall(rf"({CODE_RE}) (\d+)r (\d+\.\d)s", m.group(3))]
        return m.group(1), m.group(2), obs, parse_angle(m.group(4) or "")
    m = re.fullmatch(rf"{NUM} / {NUM} / (.*?)(?: / (.*))?", line)
    if m:
        obs = [(CODES[c], int(r), float(s)) for r, s, c in
               re.findall(rf"(\d+) in (\d+\.\d) @ ({CODE_RE})", m.group(3))]
        return m.group(1), m.group(2), obs, parse_angle(m.group(4) or "")
    m = re.fullmatch(rf"Vert at {NUM}, depth {NUM}", line)
    if m:
        obs, coef = [], 1.0
        while it and it[0].startswith("    "):
            sub = it.pop(0).strip()
            mm = re.fullmatch(rf"({CODE_RE})\s+(\d+) rev\s+(\d+\.\d) sec", sub)
            if mm:
                obs.append((CODES[mm.group(1)], int(mm.group(2)), float(mm.group(3))))
            else:
                coef = parse_angle(sub)
        return m.group(1), m.group(2), obs, coef
    return None


def parse(text, meters):
    b = Book(meters)
    lines = [l.rstrip() for l in text.splitlines()]
    it = list(lines)
    redo = False
    while it:
        line = it.pop(0)
        s = line.strip()
        if not s:
            continue
        m = re.search(r"units (metres|feet)", s)
        if m and b.units is None:
            b.units = "m" if m.group(1) == "metres" else "ft"
            continue
        m = re.fullmatch(r"(?:Meter s/n|Using meter #|current meter) ?([A-Z0-9-]+)(?: \(spin test ok\))?", s)
        if m and b.meter is None:
            b.meter = m.group(1)
            continue
        m = re.fullmatch(r"(?:Meter changed to s/n |swapped meter here -> #|from here on meter )([A-Z0-9-]+)", s)
        if m:
            b.meter = m.group(1)
            continue
        m = re.fullmatch(r"(?:Units now |tag line & rod in |all readings in )(feet|metres)(?: from here on| from here \(tag swapped\))?", s)
        if m:
            b.units = "ft" if m.group(1) == "feet" else "m"
            continue
        m = (re.fullmatch(rf"GH {NUM} (m|ft) at (.+)", s) or re.fullmatch(rf"Gauge {NUM} (m|ft) (.+)", s)
             or re.fullmatch(rf"gage ht {NUM} (m|ft) @ (.+)", s))
        if m:
            v = float(m.group(1)) * (FT if m.group(2) == "ft" else 1)
            b.gh.append((parse_clock(m.group(3)), v))
            continue
        m = re.fullmatch(rf"(.+) gage reads {NUM} (m|ft)", s)
        if m:
            b.gh.append((parse_clock(m.group(1)), float(m.group(2)) * (FT if m.group(3) == "ft" else 1)))
            continue
        # edges
        m = (re.fullmatch(rf"[LR]EW {NUM}, d {NUM}", s) or re.fullmatch(rf"[LR]EW @ {NUM} depth {NUM}", s)
             or re.fullmatch(rf"[LR]EW {NUM} depth {NUM} \(wall\)", s)
             or re.fullmatch(rf"edge @ {NUM} against concrete wall, {NUM} deep", s)
             or re.fullmatch(rf"(?:left|right) abutment face {NUM}, d {NUM}", s)
             or re.fullmatch(rf"[LR]EW is the wall at {NUM}; depth there {NUM}", s))
        if m:
            b.add_edge(m.group(1), m.group(2))
            continue
        m = (re.fullmatch(rf"(?:Left|Right) edge of water at {NUM}, zero depth", s)
             or re.fullmatch(rf"water's edge (?:left|right) bank {NUM}, nil depth", s)
             or re.fullmatch(rf"[LR]EW {NUM} \(sloping bank, dry\)", s))
        if m:
            b.add_edge(m.group(1), "0")
            continue
        m = (re.fullmatch(rf"PIER face {NUM} d {NUM} \| face {NUM} d {NUM}", s)
             or re.fullmatch(rf"hit pier: first face {NUM} \({NUM} deep\), far face {NUM} \({NUM} deep\)", s))
        if m:
            b.add_edge(m.group(1), m.group(2))
            b.add_edge(m.group(3), m.group(4), new_span=True)
            continue
        m = re.fullmatch(rf"pier from {NUM} \(d {NUM}\) to {NUM} \(d {NUM}\)", s)
        if m:
            b.add_edge(m.group(1), m.group(2))
            b.add_edge(m.group(3), m.group(4), new_span=True)
            continue
        # void lines
        if (s.startswith("~~") or s.startswith("VOID ") or "<- scratch this" in s
                or s.startswith("[crossed out]") or s.startswith("(disregard)")):
            continue
        # redo and errata
        m = (re.fullmatch(rf"Redo {NUM}:", s) or re.fullmatch(rf"went back to {NUM} \(.*\):", s)
             or re.fullmatch(rf"{NUM} again:", s))
        if m:
            continue                          # the vertical that follows replaces the earlier one
        m = (re.fullmatch(rf"Correction: depth at {NUM} = {NUM}", s) or re.fullmatch(rf"NB depth @ {NUM} misread, s/b {NUM}", s)
             or re.fullmatch(rf"{NUM} depth should have been {NUM}", s))
        if m:
            b.verts[round(b.m(m.group(1)), 6)]["depth_m"] = b.m(m.group(2))
            continue
        v = try_vertical(s, it)
        if v:
            b.add_vertical(*v)
            continue
        if re.match(r"(DISCHARGE MEASUREMENT NOTES|Q-meas|Date |Sta\s+Depth)", s):
            continue
        raise ValueError(f"unparsed line: {line!r}")
    return b


def vertical_velocity(meters, obs, coef):
    v = {f: point_v(meters, serial, revs, secs) for f, revs, secs, serial in obs}
    if set(v) == {"0.6"}:
        m = v["0.6"]
    elif set(v) == {"0.2", "0.8"}:
        m = (v["0.2"] + v["0.8"]) / 2
    elif set(v) == {"0.2", "0.6", "0.8"}:
        m = ((v["0.2"] + v["0.8"]) / 2 + v["0.6"]) / 2
    else:
        raise ValueError(f"observation set {sorted(v)}")
    return m * coef


def compute(meters, spans):
    Q = A = 0.0
    for pts in spans:
        pts = sorted(pts, key=lambda p: p["sta_m"])
        vel = [None if p["kind"] == "edge" else vertical_velocity(meters, p["obs"], p["coef"]) for p in pts]
        n = len(pts) - 1
        for i, p in enumerate(pts):
            if p["kind"] == "edge":
                vel[i] = 0.0 if p["depth_m"] == 0 else 0.7 * vel[1 if i == 0 else n - 1]
        for i, p in enumerate(pts):
            if i == 0:
                w = (pts[1]["sta_m"] - pts[0]["sta_m"]) / 2
            elif i == n:
                w = (pts[n]["sta_m"] - pts[n - 1]["sta_m"]) / 2
            else:
                w = (pts[i + 1]["sta_m"] - pts[i - 1]["sta_m"]) / 2
            A += p["depth_m"] * w
            Q += vel[i] * p["depth_m"] * w
    return Q, A


def gauge_mean(readings):
    readings = sorted(readings)
    if len(readings) == 1:
        return readings[0][1]
    area = sum((h0 + h1) / 2 * (t1 - t0) for (t0, h0), (t1, h1) in zip(readings, readings[1:]))
    return area / (readings[-1][0] - readings[0][0])


def main():
    book_path, out_path = sys.argv[1], sys.argv[2]
    meters = load_meters("/app/data/meters.csv")
    b = parse(open(book_path, encoding="utf-8").read(), meters)
    Q, A = compute(meters, b.spans)
    with open(out_path, "w") as fh:
        json.dump({"discharge_m3s": Q, "area_m2": A, "mean_velocity_ms": Q / A,
                   "mean_gauge_height_m": gauge_mean(b.gh)}, fh, indent=1)


if __name__ == "__main__":
    main()
