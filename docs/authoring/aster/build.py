"""Aster lesson for SGF 0.18.0. Python 3.10+. No game or SDK required.
Only writes a NEW output directory. Does not create or modify Skyrim records.
"""
import argparse
import json
import math
import re
import struct
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    obj = {}
    for k, v in pairs:
        require(k not in obj, f"duplicate key: {k}")
        obj[k] = v
    return obj


def validate(p):
    require(isinstance(p, dict) and set(p) == {
        "id", "label", "plugin", "forms", "capacity", "rpm", "damage",
        "grip", "support", "rear", "front"
    }, "use the exact fields in aster.json")
    require(re.fullmatch(r"[a-z][a-z0-9_-]*(?:\.[a-z0-9][a-z0-9_-]*)+",
                         p["id"]) and len(p["id"]) <= 47, "bad dotted id")
    require(p["id"].split(".")[0] not in {"con", "prn", "aux", "nul"} and
            not re.match(r"^(com|lpt)[0-9]\.", p["id"]), "reserved filename")
    require(re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,59}\.esp", p["plugin"]),
            "use a short ASCII .esp name for this exercise")
    require(not re.fullmatch(r"(?i)(?:con|prn|aux|nul|com[0-9]|lpt[0-9])\.esp", p["plugin"]),
            "reserved plugin filename")
    label = p["label"]
    require(isinstance(label, str) and label.strip() and label.isprintable()
            and len(label.encode()) <= 255, "bad label")
    forms = p["forms"]
    require(isinstance(forms, dict) and set(forms) == {
        "WEAP", "MISC", "STAT", "ARTO", "SPEL", "SOUN", "SNDR"
    }, "need seven local record IDs")
    for name, value in forms.items():
        require(isinstance(value, str) and re.fullmatch(r"[0-9A-Fa-f]{6}", value)
                and int(value, 16) >= 0x800, f"{name}: expected six hex digits >= 000800")
    require(len({int(v, 16) for v in forms.values()}) == 7, "duplicate local FormID")
    for key, limit in [("capacity", 500), ("rpm", 3000), ("damage", 100000)]:
        require(type(p[key]) is int and 1 <= p[key] <= limit, f"{key}: 1..{limit}")
    for key in ("grip", "support", "rear", "front"):
        xyz = p[key]
        require(isinstance(xyz, list) and len(xyz) == 3 and
                all(type(x) in (int, float) and -512 <= x <= 512 for x in xyz),
                f"{key}: expected three coordinates in [-512, 512]")
    require(math.dist(p["grip"], p["support"]) >= 0.01, "separate the grip points")
    require(p["front"][1] - p["rear"][1] >= 0.02, "front sight must be ahead on +Y")


def render(p):
    validate(p)
    uid, ids = p["id"], p["forms"]

    def ref(kind):
        return p["plugin"] + "|" + ids[kind].upper()

    # Semi-auto. Partial reload seats at 850 ms, ends at 1300 ms.
    # Empty reload inserts at 950 ms, readies at 1450 ms and ends at 1700 ms.
    numbers = (0, p["rpm"], p["capacity"], 200, 1100, 180,
               850, 1300, 950, 1450, 1700, 1800, 1, 120)
    strings = (uid, p["label"], ref("WEAP"), ref("MISC"), uid + ".v1",
               "SGF_Muzzle", "SGF_Sight", "SGF_Mag", "SGF_Bolt", ref("SNDR"), ref("ARTO"))
    profile = struct.pack("<4s14I", b"SGF4", *numbers)
    profile += b"".join(s.encode("utf-8") + b"\0" for s in strings)
    binding = struct.pack("<4sI3f48s128s128s3f", b"SGH2", int(ids["SPEL"], 16),
                          *p["grip"], uid.encode(), ref("WEAP").encode(),
                          ref("MISC").encode(), *p["support"])

    # Local offsets for the lesson's three identity transforms. Zero endpoints
    # let the host restore the resting pose after each action.
    keys = []
    for action, node, peak, y, z, roll in [
        (0, 2, 0.32, -1.4, 0, 0),        # shot, bolt
        (1, 0, 0.48, 0, 0.8, 16),        # inspect, whole model
        (4, 1, 0.34, 0, -4, 0),          # partial reload, magazine
        (5, 1, 0.30, 0, -4, 0),          # empty reload, magazine
    ]:
        end = {4: 850 / 1300, 5: 950 / 1700}.get(action, 1)
        frames = [(0, 0), (peak, 1), (end, 0)]
        if end < 1:
            frames.append((1, 0))
        for t, scale in frames:
            keys.append(struct.pack("<II7f", action, node, t, 0, y * scale, z * scale,
                                    0, roll * scale, 0))
    motion = struct.pack("<4sII7f48s", b"SGM1", len(keys), 1,
                         0.5, 0.08, 1.5, 0.6, 38, 4, 1, uid.encode())
    for node in (b"SGF_Rig", b"SGF_Mag", b"SGF_Bolt"):
        motion += struct.pack("<40s3f", node, 0, 0, 0)
    motion += b"".join(keys) + struct.pack("<IfI", 0, 0, int(ids["SOUN"], 16))

    def vector(key):
        return ",".join(f"{n:.5f}" for n in p[key])

    ini = f"""[Input]
ExclusiveFire=1
ReloadKey=35

[Ballistics]
Version=1
Mode=1
Damage={p['damage']}
Distance=12000

[Damage]
Version=1
Mode=1
Source=0
HeadPct=300

[Aim]
Enabled=1
Rear={vector('rear')}
Front={vector('front')}
EyeDistance=8
Zoom=1
ThirdZoom=1
"""
    return {"sgfp": profile, "sgh": binding, "sgm": motion, "ini": ini.encode("ascii")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--check", action="store_true", help="compare generated files without writing")
    args = parser.parse_args()
    try:
        data = json.loads(args.source.read_text("utf-8-sig"), object_pairs_hook=unique)
        files = render(data)
        if not args.check:
            args.output.mkdir(exist_ok=False)
        folder = args.output / "SKSE" / "Plugins" / "SGF" / "Weapons"
        if not args.check:
            folder.mkdir(parents=True)
        for extension, expected in files.items():
            path = folder / (data["id"] + "." + extension)
            if not args.check:
                with path.open("xb") as out:
                    out.write(expected)
            require(path.read_bytes() == expected, f"file differs: {path}")
            print(f"OK {path.name} ({len(expected)} bytes)")
    except (ValueError, OSError, TypeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
