"""Read-only checks for the Aster exercise. Only small, regular Skyrim SE ESPs.
Use xEdit for compressed records, extended fields and full asset validation.
"""
import argparse
import json
import struct
from pathlib import Path

from build import require, unique, validate


def fields(block):
    result = {}
    offset = 0
    while offset < len(block):
        tag, size = struct.unpack_from("<4sH", block, offset)
        require(tag != b"XXXX", "extended field: use xEdit")
        offset += 6
        require(offset + size <= len(block), "truncated field")
        result.setdefault(tag, []).append(block[offset:offset+size])
        offset += size
    return result


def records(buf, start, end, depth=0):
    require(depth <= 12, "unexpected group nesting")
    while start < end:
        require(start + 24 <= end, "truncated record header")
        tag, size, flags, key = struct.unpack_from("<4sIII", buf, start)
        group = tag == b"GRUP"
        stop = start + size + (0 if group else 24)
        require(start + 24 <= stop <= end, "bad group or record length")
        if group:
            yield from records(buf, start + 24, stop, depth + 1)
        else:
            yield tag, flags, key, buf[start+24:stop]
        start = stop


def verify(p, plugin):
    validate(p)
    require(plugin.name.lower() == p["plugin"].lower(), "plugin filename differs from JSON")
    require(plugin.stat().st_size <= 32 * 1024 * 1024, "large plugin: use xEdit")
    buf = plugin.read_bytes()
    items = records(buf, 0, len(buf))
    kind, flags, _, head = next(items)
    require(kind == b"TES4" and not flags & (0x1 | 0x200 | 0x40000),
            "expected regular, non-light, uncompressed ESP header")
    masters = [v.rstrip(b"\0").lower() for v in fields(head).get(b"MAST", [])]
    require(b"sgf.esm" in masters and b"skyrim.esm" in masters, "missing master")
    sgf = masters.index(b"sgf.esm") << 24
    right = (masters.index(b"skyrim.esm") << 24) | 0x13F42
    ids = {name: (len(masters) << 24) | int(s, 16) for name, s in p["forms"].items()}
    wanted = {v: k for k, v in ids.items()}
    found = {}
    for kind, flags, key, data in items:
        if key not in wanted:
            continue
        role = wanted[key]
        require(kind == role.encode(), f"{role} has wrong record type {kind!r}")
        require(role not in found and not flags & 0x20, f"deleted or repeated {role}")
        require(not flags & 0x40000, f"{role} compressed: use xEdit")
        found[role] = fields(data)
    missing = set(ids) - set(found)
    require(not missing, "missing own records: " + ", ".join(sorted(missing)))

    def link(role, tag, target):
        require(found[role].get(tag) == [struct.pack("<I", target)],
                f"check {role} {tag.decode()}")

    def tags(role):
        return {key for v in found[role].get(b"KWDA", []) for key, in struct.iter_unpack("<I", v)}

    weapon = tags("WEAP")
    require(sgf + 0x800 in weapon and sgf + 0x801 in weapon and sgf + 0x802 not in weapon,
            "expected the SGF firearm and two-hand keywords")
    require(sgf + 0x803 in tags("MISC"), "missing SGF cartridge keyword")
    link("WEAP", b"ETYP", right)
    link("WEAP", b"WNAM", ids["STAT"])
    link("SOUN", b"SDSC", ids["SNDR"])
    for role in ("WEAP", "STAT", "MISC", "ARTO"):
        require(found[role].get(b"MODL", [b""])[0].rstrip(b"\0"), f"{role} lacks a model path")
    for role in ("WEAP", "MISC"):
        require(found[role].get(b"FULL", [b""])[0].rstrip(b"\0"), f"{role} lacks a display name")
    require(any(v.rstrip(b"\0") for v in found["SNDR"].get(b"ANAM", [])), "missing sound path")
    print("OK: 7 local records, keywords, right hand, WNAM, SDSC, names and path fields.")
    print("Check actual assets, effects, overrides and behavior separately.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("plugin", type=Path)
    args = parser.parse_args()
    try:
        verify(json.loads(args.source.read_text("utf-8-sig"), object_pairs_hook=unique), args.plugin)
    except (ValueError, OSError, TypeError, struct.error, StopIteration) as exc:
        parser.error(str(exc) or "empty ESP")
