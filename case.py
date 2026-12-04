"""Parametric 2-piece case for the banime40 v2.0 PCB.

Frame: switch-side (typing) view, x right, y up, origin at the PCB's
bottom-left corner, z up from the bottom of the tray. All exposed flat faces
are multiples of the 0.2 mm layer height.

    uv run python case.py          # writes build/
"""
from pathlib import Path

import cadquery as cq

# --- PCB ---------------------------------------------------------------
PITCH = 19.05
COLS, ROWS = 10, 4
PCB_W, PCB_H, PCB_R = COLS * PITCH, ROWS * PITCH, 1.6
PCB_T = 1.6

# --- height stack (z up from tray bottom) ------------------------------
FLOOR = 1.2            # under the Pro Micro
FLOOR_MAIN = 2.0       # everywhere else
TRAY_H = 10.6          # floor + clearance + PCB front parts, up to PCB back face
PLATE_T = 1.6
PLATE_TOP_TO_PCB = 5.15
TOP_H = 5.2            # plate + skirt down to the seam
TOTAL_H = TRAY_H + TOP_H
PLATE_BOT = TOTAL_H - PLATE_T
PCB_FRONT_Z = TRAY_H - PCB_T

# --- walls / seam ------------------------------------------------------
CLEAR = 0.3            # PCB to inner wall
SKIRT = 1.2            # top's outer skirt, flush with the tray's outer face
TONGUE = 0.9           # tray's inner tongue
LAP_GAP = 0.15         # skirt to tongue
OUT = CLEAR + TONGUE + LAP_GAP + SKIRT   # PCB edge to outer face on the short ends
LAP_Z = 2.0            # lap joint depth
TONGUE_Z_GAP = 0.2     # tongue top below the seam; the skirt bottoms out on the rabbet floor instead

# --- switch hole -------------------------------------------------------
HOLE = 14.2

# --- pillars: M2 standoff glued into the top, one bolt up from the tray ---
STANDOFF_D, STANDOFF_L = 3.15, 10.0
POCKET_D = 3.4
SLOT_DEPTH = 4.0              # glued length of the standoff in the top, above the seam
STANDOFF_GAP = 0.6            # standoff end to the tray's pocket floor
POCKET_FLOOR = TRAY_H + SLOT_DEPTH - STANDOFF_L - STANDOFF_GAP   # also the top of the bolt ledge
BOLT_D = 2.3
CRATER_D = 4.2                # countersink mouth; M2 flat head measures O3.7 with a ~0.45 rim, and the printed mouth squishes ~0.3
CRATER_STRAIGHT = 1.0         # straight section before the 90 deg cone; the head face sits ~0.8 below the face
CRATER_H = (CRATER_D - BOLT_D) / 2   # cone height down to the bolt hole
PILLAR_C = POCKET_D / 2 + CLEAR + 0.8   # pillar centre beyond the PCB edge
PILLAR_WALL = POCKET_D / 2 + 1.2        # material from pillar centre to outer face
LONG_OUT = PILLAR_C + PILLAR_WALL       # PCB edge to outer face on the long edges
PILLAR_X = [5.0, PCB_W / 2, PCB_W - 5.0]
PILLARS = [(x, y) for x in PILLAR_X for y in (-PILLAR_C, PCB_H + PILLAR_C)]

# --- USB-C -------------------------------------------------------------
USB_Y = PCB_H - 28.3
USB_W, USB_TOP = 13.0, 7.2
RECESS_X1, RECESS_HALF_Y = 34.5, 10.5   # thin-floor area under the Pro Micro

# --- laptop feet: strips glued under the tray, resting between MacBook key rows
FOOT_SPAN = 74.0       # between the two foot lines: 4 rows on a 14" MacBook Pro
FOOT_W, FOOT_L = 2.0, 12.0
FOOT_H = 1.4           # proud of the bottom face; 1.4 won on the gauges (2.0 was also tried)
FOOT_FILLET = 0.8      # contact edge; the plan-view ends are full rounds
# two bars, each carrying a pair of feet, sunk flush into the floor of tray_feet.stl
BAR_W, BAR_T = 16.0, 1.0   # the gauges' width; plate thickness = pocket depth, floor left under it is 1.0
BAR_FIT = 0.3          # per side, bar to pocket
BAR_R = 1.5            # bar corner radius; the pocket's is BAR_R + BAR_FIT
HOLE_FIT = 0.3         # per side, foot to the through hole in the remaining floor
FOOT_LEN = (FLOOR_MAIN - BAR_T) + FOOT_H   # from the plate's underside: remaining floor + proud part
USB_RECESS_X1, USB_RECESS_HALF_Y = 10.0, 6.0   # tray_feet.stl: thin floor only under the USB-C shell
FOOT_X = [20.0, PCB_W - 20.0]   # bar centres
FOOT_Y = [PCB_H / 2 - FOOT_SPAN / 2, PCB_H / 2 + FOOT_SPAN / 2]
# gauge variants (span, width, height), as printed: the nominal one plus one change each
GAUGES = [(74.0, 2.0, 2.0), (73.5, 2.0, 2.0), (74.5, 2.0, 2.0),
          (74.0, 1.6, 2.0), (74.0, 2.4, 2.0), (74.0, 2.0, 1.4), (74.0, 2.0, 2.6)]
GAUGE_W, GAUGE_T = 16.0, 1.6

OUT_DIR = Path(__file__).parent / "build"


def box(x0, x1, y0, y1, z0, z1):
    return (cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False)
            .translate((x0, y0, z0)))


def cyl(x, y, r, z0, z1):
    return (cq.Workplane("XY").workplane(offset=z0).center(x, y)
            .circle(r).extrude(z1 - z0))


def rrect(off, z0, z1):
    """PCB outline grown by `off`, extruded z0..z1."""
    return (box(-off, PCB_W + off, -off, PCB_H + off, z0, z1)
            .edges("|Z").fillet(PCB_R + off))


def orect(d, z0, z1):
    """Outer shape (solid, flush long-edge walls that carry the pillars) shrunk by `d`."""
    return (box(-OUT + d, PCB_W + OUT - d, -LONG_OUT + d, PCB_H + LONG_OUT - d, z0, z1)
            .edges("|Z").fillet(PCB_R + OUT - d))


def key_centres():
    return [(PITCH / 2 + PITCH * i, PITCH / 2 + PITCH * j)
            for i in range(COLS) for j in range(ROWS)]


def switch_hole(cx, cy):
    h = HOLE / 2
    return box(cx - h, cx + h, cy - h, cy + h, PLATE_BOT - 0.1, TOTAL_H + 0.1)


def union_all(parts):
    out = None
    for p in parts:
        out = p if out is None else out.union(p)
    return out


def tray_pillar_cuts():
    """Standoff pocket, bolt hole, and the bottom-face countersink."""
    parts = []
    for x, y in PILLARS:
        cone = (cq.Workplane("XY").workplane(offset=CRATER_STRAIGHT).center(x, y)
                .circle(CRATER_D / 2).workplane(offset=CRATER_H)
                .circle(BOLT_D / 2).loft(combine=True))
        parts += [cyl(x, y, POCKET_D / 2, POCKET_FLOOR, TRAY_H + 0.1),
                  cyl(x, y, BOLT_D / 2, -0.1, POCKET_FLOOR + 0.1),
                  cyl(x, y, CRATER_D / 2, -0.1, CRATER_STRAIGHT),
                  cone]
    return union_all(parts)


def top_pillar_cuts():
    """Blind slot the standoff is glued into."""
    return union_all(cyl(x, y, POCKET_D / 2, TRAY_H - 0.1, TRAY_H + SLOT_DEPTH)
                     for x, y in PILLARS)


def build_tray(feet=False):
    """feet=True is the laptop variant: only the USB-C shell needs the thin floor, and the floor
    carries the foot bars."""
    body = orect(0, 0, TRAY_H).cut(rrect(CLEAR, FLOOR_MAIN, TRAY_H + 1))
    # thin the floor under the Pro Micro, which hangs down to FLOOR + 0.35
    x1, hy = (USB_RECESS_X1, USB_RECESS_HALF_Y) if feet else (RECESS_X1, RECESS_HALF_Y)
    recess = box(-CLEAR, x1, USB_Y - hy, USB_Y + hy, FLOOR, FLOOR_MAIN + 0.1)
    body = body.cut(recess)
    z0 = TRAY_H - LAP_Z
    # rabbet for the top's skirt, open to the outside
    rabbet = (orect(-0.1, z0, TRAY_H + 0.1)
              .cut(orect(SKIRT + LAP_GAP, z0 - 1, TRAY_H + 1)))
    tongue_relief = orect(SKIRT + LAP_GAP, TRAY_H - TONGUE_Z_GAP, TRAY_H + 1)
    body = body.cut(rabbet).cut(tongue_relief).cut(tray_pillar_cuts())
    usb = (box(-6, 0, USB_Y - USB_W / 2, USB_Y + USB_W / 2, -1, USB_TOP)
           .edges("|X and >Z").fillet(2.0))
    body = body.cut(usb)
    return body.cut(foot_bar_cuts()) if feet else body


def build_top():
    body = (orect(0, TRAY_H, TOTAL_H).cut(rrect(CLEAR, TRAY_H - 1, PLATE_BOT))
            .cut(top_pillar_cuts()))
    z0 = TRAY_H - LAP_Z
    skirt = orect(0, z0, TRAY_H).cut(orect(SKIRT, z0 - 1, TRAY_H + 1))
    body = body.union(skirt)
    for cx, cy in key_centres():
        body = body.cut(switch_hole(cx, cy))
    return body


def to_print_orientation(top):
    """Plate face on the bed."""
    return top.rotate((0, 0, 0), (1, 0, 0), 180).translate((0, PCB_H, TOTAL_H))


def stadium(x, y, l, w, z0, z1):
    """Strip along x with fully rounded ends; l and w are overall sizes."""
    return (cq.Workplane("XY").workplane(offset=z0).center(x, y)
            .slot2D(l, w).extrude(z1 - z0))


def foot(x, y, w, z0, z1):
    """A strip with its contact (top) edge filleted, keeping a flat of at least 0.4."""
    r = min(FOOT_FILLET, w / 2 - 0.2)
    return stadium(x, y, FOOT_L, w, z0, z1).faces(">Z").edges().fillet(r)


def foot_bar_cuts():
    """Floor pockets (from the inside) for the two bars, and the holes the feet pass through."""
    pockets = [box(x - BAR_W / 2 - BAR_FIT, x + BAR_W / 2 + BAR_FIT, -CLEAR, PCB_H + CLEAR,
                   FLOOR_MAIN - BAR_T, FLOOR_MAIN + 0.1).edges("|Z").fillet(BAR_R + BAR_FIT)
               for x in FOOT_X]
    holes = [stadium(x, y, FOOT_L + 2 * HOLE_FIT, FOOT_W + 2 * HOLE_FIT, -0.1, FLOOR_MAIN - BAR_T + 0.1)
             for x in FOOT_X for y in FOOT_Y]
    return union_all(pockets + holes)


def build_foot_bar():
    """One bar, in print orientation: plate on the bed, feet up. Installed it is flipped, the plate
    sunk flush in the tray floor and the feet poking out through the holes."""
    plate = box(-BAR_W / 2, BAR_W / 2, 0, PCB_H, 0, BAR_T)
    bar = plate.edges("|Z").fillet(BAR_R)
    for y in FOOT_Y:
        bar = bar.union(foot(0, y, FOOT_W, BAR_T - 0.1, BAR_T + FOOT_LEN))
    return bar


def build_foot_bars():
    return union_all(build_foot_bar().translate((i * (BAR_W + 6), 0, 0)) for i in range(2))


def installed_foot_bar(x):
    """build_foot_bar() as it sits in the tray."""
    return (build_foot_bar().rotate((0, 0, 0), (1, 0, 0), 180)
            .translate((x, PCB_H, FLOOR_MAIN)))


def build_gauge(span, w, h):
    """Strip as deep as the case with two integral feet, printed feet-up.
    The engraved label (span / width / height) is on the face under the feet's side."""
    depth = PCB_H + 2 * LONG_OUT
    mid = depth / 2
    body = box(0, GAUGE_W, 0, depth, 0, GAUGE_T)
    for y in (mid - span / 2, mid + span / 2):
        body = body.union(foot(GAUGE_W / 2, y, w, GAUGE_T, GAUGE_T + h))
    label = (cq.Workplane("XY").workplane(offset=GAUGE_T).center(GAUGE_W / 2, mid)
             .transformed(rotate=(0, 0, 90))
             .text(f"{span:g} / {w:g} / {h:g}", 6, -0.4, combine=False))
    return body.cut(label)


def keepouts():
    """Envelopes of what lives inside the case, for interference checks."""
    pcb = rrect(0, PCB_FRONT_Z, TRAY_H)
    pro_micro = box(0, 32.5, USB_Y - 9, USB_Y + 9, FLOOR + 0.35, PCB_FRONT_Z)
    usb_shell = box(-0.5, 0, USB_Y - 4.5, USB_Y + 4.5, FLOOR + 0.35, FLOOR + 0.35 + 3.4)
    parts_zone = rrect(0, PCB_FRONT_Z - 1.95, PCB_FRONT_Z)   # sockets, diodes
    return pcb.union(pro_micro).union(usb_shell).union(parts_zone)


def standoffs():
    """Standoffs seated at the bottom of the top's slots."""
    top_z = TRAY_H + SLOT_DEPTH
    return union_all(cyl(x, y, STANDOFF_D / 2, top_z - STANDOFF_L, top_z) for x, y in PILLARS)


# Top-left corner (typing view): corner radius, pillar, lap joint, USB notch, 2x2 key holes.
COUPON = (-3, 38, 38, PCB_H + LONG_OUT + 1)


def build_coupon(part, region):
    x0, x1, y0, y1 = region
    return part.intersect(box(x0, x1, y0, y1, -1, TOTAL_H + 1))


def report(name, wp):
    s = wp.val()
    bb = s.BoundingBox()
    print(f"{name:6s} vol={s.Volume()/1000:7.2f} cm3  "
          f"bbox={bb.xlen:6.1f} x {bb.ylen:5.1f} x {bb.zlen:4.1f}  valid={s.isValid()}")


def export(wp, name, compound=False):
    if compound:
        wp = cq.Workplane().newObject([cq.Compound.makeCompound(wp.vals())])
    cq.exporters.export(wp, str(OUT_DIR / name), tolerance=0.01, angularTolerance=0.1)


def main():
    OUT_DIR.mkdir(exist_ok=True)
    tray, top = build_tray(), build_top()
    report("tray", tray)
    report("top", top)

    for a, b, label in [(tray, top, "tray/top"),
                        (tray, keepouts(), "tray/PCB+ProMicro"),
                        (top, keepouts(), "top/PCB+ProMicro"),
                        (tray, standoffs(), "tray/standoffs"),
                        (top, standoffs(), "top/standoffs")]:
        v = a.intersect(b).val().Volume()
        print(f"overlap {label:20s} {v:8.3f} mm3")

    export(tray, "tray.stl")
    export(to_print_orientation(top), "top.stl")
    c_tray, c_top = build_coupon(tray, COUPON), build_coupon(top, COUPON)
    report("cp/tray", c_tray)
    report("cp/top", c_top)
    export(c_tray, "coupon_tray.stl")
    export(to_print_orientation(c_top), "coupon_top.stl")
    tray_feet = build_tray(feet=True)
    report("trayft", tray_feet)
    export(tray_feet, "tray_feet.stl")
    export(build_foot_bars(), "foot_bars.stl")
    for x in FOOT_X:
        v = tray_feet.intersect(installed_foot_bar(x)).val().Volume()
        print(f"overlap tray_feet/foot bar x={x:g}  {v:8.3f} mm3")
    gauges = [build_gauge(*g).translate((i * (GAUGE_W + 4), 0, 0))
              for i, g in enumerate(GAUGES)]
    export(cq.Workplane().add([g.val() for g in gauges]), "coupon_feet.stl", compound=True)
    asm = cq.Assembly().add(tray, name="tray").add(top, name="top")
    asm.save(str(OUT_DIR / "case.step"))


if __name__ == "__main__":
    main()
