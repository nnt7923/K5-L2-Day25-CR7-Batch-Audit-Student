"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The group wrote the other lot rules (L-Z against the ground plane, L-SIZE, L-XY) and the
thresholds in ket-qua/audit_plan.md: a lot is flagged only when it deviates from both the
README reference and the median of the other lots.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}
        self._planes = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def ground_plane(self, frame):
        """Robust road plane of one frame, or None when the fit is unusable.

        Kept for reference: on this data the road is not a plane (slopes and kerbs), so a frame-wide
        fit misplaces the ground of a lot by up to 0.4 m. ground_z() uses the local ring instead."""
        if frame in self._planes:
            return self._planes[frame]
        pts = self.points(frame)
        near = pts[np.hypot(pts[:, 0], pts[:, 1]) <= MAX_RANGE]
        plane = None
        if len(near) >= 500:
            mask = near[:, 2] <= np.percentile(near[:, 2], 30)
            for _ in range(4):
                if mask.sum() < 100:
                    break
                design = np.c_[near[mask, 0], near[mask, 1], np.ones(int(mask.sum()))]
                coef, *_ = np.linalg.lstsq(design, near[mask, 2], rcond=None)
                residual = near[:, 2] - (coef[0] * near[:, 0] + coef[1] * near[:, 1] + coef[2])
                mask = np.abs(residual) <= 0.15
                plane = coef
            if plane is not None and not np.all(np.isfinite(plane)):
                plane = None
        self._planes[frame] = plane
        return plane

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """Ground height under the box: 5th percentile of the 0–4 m ring around the footprint.

        The ring is local on purpose: a frame-wide plane is off by up to 0.4 m on these roads."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----
# Thresholds come from ket-qua/audit_plan.md §2: a lot only gets an L-* flag when it
# deviates from BOTH anchors, (a) the README reference and (b) the median of the other lots.
# A class needs MIN_CLASS boxes before its median counts as evidence; below that the
# warning stays a reason to open boxes and Hold, never a lot-level conclusion.

MIN_CLASS = 5      # boxes of one class needed before its median is evidence
Z_TOL = 0.30       # |median (base - ground_z)|, metres — the same 0.3 m as code E2 in the README
REF_TOL = 0.25     # |median base - REF_BASE|, metres
LOT_TOL = 0.20     # |median base - median of the other lots|, metres
Z_PEER_TOL = 0.25  # |median (base - ground) - same metric of the other lots|, metres:
                   # the ring that measures the ground moves with the box, so 0.05-0.10 m of that
                   # metric is measurement noise; 0.25 m keeps the rule above it
SIZE_TOL = 0.10    # how far the mean size ratio sits from 1, e.g. 0.10 = a 10% scale error
UNIFORM_TOL = 1.06 # max/min of the three ratios: a whole-lot resize scales l, w and h together
INSIDE_TOL = 0.70  # share of boxes inside Table 4.3
SHIFT_TOL = 0.25   # |median (point centre - box centre)|, metres
OTHER_FACTOR = 2.0 # how many times the other lots' median a signal must beat
YAW_TOL = 135.0    # degrees between a Cyclist and the nearest Car within YAW_RADIUS
YAW_RADIUS = 8.0   # metres
YAW_MARGIN = 0.20  # points over the other lots' median ratio
MIN_YAW_SAMPLE = 30  # Cyclist-with-Car pairs before the ratio can become a lot-level flag
STATS = {}         # lot name -> per-class medians, filled by lot_stats() before the rules run
YAW = {}           # lot name -> (flipped, pairs) Cyclist/Car yaw comparisons


def lot_stats(name, lot, ctx):
    """Per-class medians of one lot: base, base - ground, l/w/h, share inside Table 4.3, centre shift."""
    stats = {}
    for cls in SIZES:
        boxes = [b for b in lot if b["label"] == cls]
        if not boxes:
            continue
        z_off, shift = [], []
        for box in boxes:
            ground = ctx.ground_z(box)
            if ground is not None:
                z_off.append(base(box) - ground)
            points = ctx.points_in(box)
            if len(points) >= 3:
                shift.append((float(points[:, 0].mean()) - box["x"], float(points[:, 1].mean()) - box["y"]))
        bounds = SIZES[cls]
        inside = sum(all(bounds[i][0] <= b[k] <= bounds[i][1] for i, k in enumerate("lwh")) for b in boxes)
        stats[cls] = {
            "n": len(boxes),
            "base": statistics.median(base(b) for b in boxes),
            "z_off": statistics.median(z_off) if z_off else None,
            "z_sign": (max(sum(v > 0 for v in z_off), sum(v < 0 for v in z_off)) / len(z_off)) if z_off else None,
            "lwh": tuple(statistics.median(b[k] for b in boxes) for k in "lwh"),
            "inside": inside / len(boxes),
            "shift": (statistics.median(s[0] for s in shift), statistics.median(s[1] for s in shift)) if shift else None,
        }
    return stats


def other_lots(name, cls):
    """Per-class stats of every lot except `name`."""
    return [stats[cls] for lot, stats in STATS.items() if lot != name and cls in stats]


def lot_yaw(lot):
    """(flipped, pairs) over Cyclist boxes and the nearest Car within YAW_RADIUS of the same frame."""
    flipped = pairs = 0
    by_frame = {}
    for box in lot:
        by_frame.setdefault(box["frame"], []).append(box)
    for group in by_frame.values():
        cars = [b for b in group if b["label"] == "Car"]
        if not cars:
            continue
        for box in group:
            if box["label"] != "Cyclist":
                continue
            near = [c for c in cars if math.hypot(c["x"] - box["x"], c["y"] - box["y"]) <= YAW_RADIUS]
            if not near:
                continue
            car = min(near, key=lambda c: math.hypot(c["x"] - box["x"], c["y"] - box["y"]))
            diff = abs(box["yaw"] - car["yaw"]) % math.tau
            pairs += 1
            flipped += math.degrees(min(diff, math.tau - diff)) > YAW_TOL
    return flipped, pairs


def batch_rule_base(lot, ctx):
    """L-Z: one class sits off the ground plane. Needs base - ground, REF_BASE and the other lots to agree."""
    evidence, flag = {}, False
    for cls, row in STATS.get(ctx.name, {}).items():
        if row["n"] < MIN_CLASS:
            continue
        evidence[f"median_base_{cls.lower()}"] = round(row["base"], 3)
        evidence[f"n_{cls.lower()}"] = row["n"]
        if row["z_off"] is None:
            continue
        evidence[f"median_z_{cls.lower()}"] = round(row["z_off"], 3)
        if abs(row["z_off"]) <= Z_TOL or row["z_sign"] < 0.6:
            continue
        if abs(row["base"] - REF_BASE[cls]) <= REF_TOL:
            continue
        peers = [s["base"] for s in other_lots(ctx.name, cls)]
        peer = statistics.median(peers) if peers else None
        if peer is not None and abs(row["base"] - peer) <= LOT_TOL:
            continue
        peer_z = [s["z_off"] for s in other_lots(ctx.name, cls) if s["z_off"] is not None]
        if peer_z:
            peer_z_med = statistics.median(peer_z)
            evidence[f"median_z_other_lots_{cls.lower()}"] = round(peer_z_med, 3)
            if abs(row["z_off"] - peer_z_med) <= Z_PEER_TOL:
                continue
        evidence[f"ref_{cls.lower()}"] = REF_BASE[cls]
        if peer is not None:
            evidence[f"base_other_lots_{cls.lower()}"] = round(peer, 3)
        flag = True
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    """L-SIZE: one class is resized by a factor. A whole-lot resize multiplies l, w and h by the
    same number, so the three ratios must agree (UNIFORM_TOL) and their mean must move SIZE_TOL.
    One dimension alone is not a lot error: Cyclist and Pedestrian boxes vary per object."""
    evidence, flag = {}, False
    for cls, row in STATS.get(ctx.name, {}).items():
        if row["n"] < MIN_CLASS:
            continue
        peers = other_lots(ctx.name, cls)
        if not peers:
            continue
        peer_inside = statistics.median(s["inside"] for s in peers)
        evidence[f"inside_{cls.lower()}"] = round(row["inside"], 2)
        if row["inside"] >= INSIDE_TOL or row["inside"] > peer_inside - 0.15:
            continue
        ratios = [row["lwh"][i] / statistics.median(s["lwh"][i] for s in peers) for i in range(3)]
        evidence[f"size_ratio_{cls.lower()}"] = [round(r, 2) for r in ratios]
        if max(ratios) / min(ratios) > UNIFORM_TOL:
            continue
        if abs(statistics.mean(ratios) - 1) <= SIZE_TOL:
            continue
        evidence[f"inside_other_lots_{cls.lower()}"] = round(peer_inside, 2)
        flag = True
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def batch_rule_center(lot, ctx):
    """L-XY: boxes shifted on the ground plane. A whole-lot shift moves every class, so it needs
    two classes over SHIFT_TOL and over OTHER_FACTOR times the other lots. A lone shifted class
    is left to the boxes opened in T4 (README: a lifted Car centre can come from seeing one face)."""
    evidence, moved = {}, []
    for cls, row in STATS.get(ctx.name, {}).items():
        if row["n"] < MIN_CLASS or row["shift"] is None:
            continue
        evidence[f"shift_{cls.lower()}"] = [round(row["shift"][0], 2), round(row["shift"][1], 2)]
        peers = [math.hypot(*s["shift"]) for s in other_lots(ctx.name, cls) if s["shift"] is not None]
        if not peers:
            continue
        mag, peer = math.hypot(*row["shift"]), statistics.median(peers)
        if mag > SHIFT_TOL and mag >= OTHER_FACTOR * peer:
            moved.append(cls)
    if len(moved) >= 2:
        evidence["shifted_classes"] = moved
    return {"flag": len(moved) >= 2, "type": "L-XY" if len(moved) >= 2 else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """L-YAW: Cyclists turned against the traffic. Compares each Cyclist yaw with the nearest Car
    within YAW_RADIUS. A lot-level flag needs MIN_YAW_SAMPLE pairs: below that the interval around
    the ratio is wider than the gap the rule measures, so the lot is a reason to open camera boxes,
    not a conclusion (audit_plan.md §5, thay đổi 15:05)."""
    flipped, pairs = YAW.get(ctx.name, (0, 0))
    evidence = {"n_cyclist_with_car": pairs}
    if pairs:
        evidence["ratio_flipped"] = round(flipped / pairs, 2)
    if pairs < MIN_YAW_SAMPLE:
        return {"flag": False, "type": "L-NONE", "evidence": evidence}
    peers = [f / p for lot, (f, p) in YAW.items() if lot != ctx.name and p >= 15]
    if not peers:
        return {"flag": False, "type": "L-NONE", "evidence": evidence}
    peer = statistics.median(peers)
    evidence["ratio_other_lots"] = round(peer, 2)
    flag = flipped / pairs > peer + YAW_MARGIN
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    prepared = {}
    STATS.clear()
    YAW.clear()
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        ctx.name = name
        prepared[name] = (boxes, ctx)
        STATS[name] = lot_stats(name, boxes, ctx)
        YAW[name] = lot_yaw(boxes)
    for name, (boxes, ctx) in prepared.items():
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
