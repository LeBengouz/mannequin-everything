"""Build a portable drawing reference from a JSON scene using the standard library."""
import argparse
import json
import math
from pathlib import Path

def number(value):
    return type(value) in (float, int) and math.isfinite(value)


def vector(value, length):
    if not isinstance(value, list) or len(value) != length or not all(map(number, value)):
        raise ValueError(f"expected {length} finite numbers, got {value!r}")
    return value


def loomis_head():
    """Build a clipped cranial ball with an integrated cheek and chin (+Z forward)."""
    rings = []
    guides = []
    # Cross-sections run from temple to temple. The two end disks remain circular.
    for x in (-.8, -.68, -.48, -.25, 0, .25, .48, .68, .8):
        radius = math.sqrt(1 - x*x)
        jaw = min(1, (.8-abs(x))/.32)
        ring = []
        for i in range(24):
            angle = i*math.tau/24
            y, z = radius*math.sin(angle), radius*math.cos(angle)
            # Extend the lower-front profile into the angle of the jaw and chin.
            if 17 <= i <= 23:
                target_y, target_z = [(-1.02,-.25),(-1.15,.02),(-1.40,.41),
                                      (-1.50,.72),(-1.20,.81),(-.83,.91),(-.41,.97)][i-17]
                y += jaw*(target_y*(1-.18*x*x)-y)
                z += jaw*(target_z*radius-z)
            ring.append((x/.8, (y+.25)/1.25, z))
        rings.append(ring)
    faces = [rings[0], rings[-1]]
    for left,right in zip(rings,rings[1:]):
        for i in range(24):
            faces.append([left[i-1],left[i],right[i],right[i-1]])
        guides.extend([(left[0],right[0]), (left[12],right[12])])
    for cap in (rings[0],rings[-1]):
        guides.extend((cap[i-1],cap[i]) for i in range(24))
        guides.extend([(cap[0],cap[12]),(cap[6],cap[18])])
    mid = rings[len(rings)//2]
    guides.extend((mid[i-1],mid[i]) for i in range(24))
    return faces, guides


def faces_for(part):
    shape = part["shape"]
    sides = part.get("sides", 12 if shape == "ellipsoid" else 6)
    if type(sides) is not int or not 3 <= sides <= 16:
        raise ValueError("sides must be an integer from 3 to 16")
    if shape == "wedge":
        ends = [[(x, -1, -1), (x, -1, 1), (x, 1, -1)] for x in (-1, 1)]
    elif shape in ("box", "beveled-box", "block-frustum", "cylinder", "cone-frustum"):
        ring = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
        if shape == "beveled-box":
            ring = [(-.72,-1),(.72,-1),(1,-.72),(1,.72),
                    (.72,1),(-.72,1),(-1,.72),(-1,-.72)]
        if shape in ("cylinder", "cone-frustum"):
            ring = [(math.cos(i * math.tau / sides), math.sin(i * math.tau / sides))
                    for i in range(sides)]
        scale = part.get("top", 0.65) if shape.endswith("frustum") else 1
        if not number(scale) or scale <= 0:
            raise ValueError("top must be positive")
        ends = [[(x * k, y, z * k) for x, z in ring] for y, k in [(-1, 1), (1, scale)]]
    elif shape == "ellipsoid":
        if sides >= 10:
            bands = []
            for latitude in (-60, -30, 0, 30, 60):
                angle = math.radians(latitude)
                bands.append([(math.cos(angle)*math.cos(i*math.tau/sides), math.sin(angle),
                               math.cos(angle)*math.sin(i*math.tau/sides)) for i in range(sides)])
            faces = []
            for i in range(sides):
                j = (i+1) % sides
                faces.extend([[(0,-1,0),bands[0][i],bands[0][j]],
                              [(0,1,0),bands[-1][i],bands[-1][j]]])
                faces.extend([a[i],a[j],b[j],b[i]] for a,b in zip(bands,bands[1:]))
            return faces
        bands = []
        for y, offset in [(-0.45, 0), (0.45, 0.5)]:
            radius = math.sqrt(1 - y*y)
            bands.append([(radius * math.cos((i+offset)*math.tau/sides), y,
                           radius * math.sin((i+offset)*math.tau/sides)) for i in range(sides)])
        lo, hi = bands
        faces = []
        for i in range(sides):
            j = (i+1) % sides
            faces.extend([[(0,-1,0), lo[i], lo[j]], [lo[i], lo[j], hi[i]],
                          [hi[i], hi[j], lo[j]], [hi[i], hi[j], (0,1,0)]])
        return faces
    else:
        raise ValueError(f"unknown shape {shape!r}")
    a, b = ends
    return [a, b] + [[a[i-1], a[i], b[i], b[i-1]] for i in range(len(a))]


def build(scene):
    parts = scene["parts"]
    if not isinstance(parts, list) or not parts:
        raise ValueError("supply at least one part")
    meshes = []
    names = set()
    for part in parts:
        name = part["name"]
        if not isinstance(name, str) or not name.strip() or name in names:
            raise ValueError("each part needs a unique nonempty name")
        names.add(name)
        center = vector(part["center"], 3)
        size = vector(part["size"], 3)
        if min(size) <= 0:
            raise ValueError(f"{name}: size must be positive")
        angles = [math.radians(v) for v in vector(part.get("rotation", [0,0,0]), 3)]
        sx, sy, sz = map(math.sin, angles)
        cx, cy, cz = map(math.cos, angles)

        def place(point):
            x, y, z = [v*s/2 for v, s in zip(point, size)]
            y, z = cx*y-sx*z, sx*y+cx*z
            x, z = cy*x+sy*z, -sy*x+cy*z
            x, y = cz*x-sz*y, sz*x+cz*y
            return [x+center[0], y+center[1], z+center[2]]

        faces, guides = loomis_head() if part["shape"] == "loomis-head" else (faces_for(part), [])
        mesh = {"name": name, "faces": [[place(p) for p in face] for face in faces],
                "center": center, "shape": part["shape"]}
        if guides:
            mesh["guides"] = [[place(a),place(b)] for a,b in guides]
        meshes.append(mesh)
    return {"title": scene.get("title", "Drawing mannequin"), "note": scene.get("note", ""),
            "view": vector(scene.get("view", [25,15]), 2),
            "perspective": scene.get("perspective") is True, "meshes": meshes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        model = build(json.loads(args.scene.read_text(encoding="utf-8-sig")))
        payload = json.dumps(model, allow_nan=False, separators=(",", ":")).replace("<", r"\u003c")
        template = (Path(__file__).resolve().parents[1] / "assets/viewer.html").read_text(encoding="utf-8")
        args.output.write_text(template.replace("__MODEL__", payload), encoding="utf-8")
    except (ValueError, KeyError, TypeError, OSError, OverflowError) as error:
        parser.exit(1, f"Could not build mannequin: {error}\n")


if __name__ == "__main__":
    main()