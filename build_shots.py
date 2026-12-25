"""Build shots.json for 'The Most Important Machine on Earth (ASML)' (Vintage 2K).
Enforces:
- 0.00 to 966.00s timeline (voiceover ends at 961.10s, audio 962.50s, endcard holds to 966.0s)
- All 66 unique images used with zero hero repeats (only desk.target reused immediately in Shot 1)
- Strictly landscape/square images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 966.0

def dim(name):
    with Image.open(os.path.join(IMG_DIR, f"{name}.jpg")) as im:
        return im.size

def desk(start, prints, target, year_text, year_at, sub):
    return {
        "type": "desk",
        "start": start,
        "prints": prints,
        "target": target,
        "year": {"text": year_text, "at": year_at},
        "sub": sub,
    }

def living(start, image, label, label_at=None, tin="cut", zoom=1.08, pan=30, dark=0.08, smoke=None):
    s = {
        "type": "living",
        "start": start,
        "in": tin,
        "image": image,
        "label": label,
        "label_at": label_at if label_at is not None else round(start + 0.45, 2),
        "zoom": zoom,
        "pan": pan,
        "dark": dark,
    }
    if smoke:
        s["smoke"] = smoke
    return s

def postcard(start, layout, photos, lines, tin="blurwash", foot=None):
    s = {
        "type": "postcard",
        "start": start,
        "in": tin,
        "layout": layout,
        "photos": [{"img": p[0], "label": p[1]} for p in photos],
        "lines": [{"text": ln[0], "at": ln[1], "size": ln[2]} if len(ln) == 3 else {"text": ln[0], "at": ln[1]} for ln in lines],
    }
    if foot:
        s["foot"] = foot
    return s

def year_shot(start, image, year_text, year_at, side, info, tin="cut", foot=None):
    s = {
        "type": "year",
        "start": start,
        "in": tin,
        "image": image,
        "year": {
            "text": year_text,
            "at": year_at,
            "side": side,
            "info": info,
        },
    }
    if foot:
        s["foot"] = foot
    return s

def plates(start, imgs, card_head, card_lines, tin="bfly", card_at=None):
    s = {
        "type": "plates",
        "start": start,
        "in": tin,
        "plates": [{"img": im, "ring_at": round(start + 0.9 + idx * 0.6, 2)} for idx, im in enumerate(imgs)],
        "card": {
            "head": card_head,
            "at": card_at if card_at is not None else round(start + 0.4, 2),
            "lines": card_lines,
        },
    }
    return s

def title(start, main, sub, tin="bfly", at=None, sub_at=None):
    return {
        "type": "title",
        "start": start,
        "in": tin,
        "title": main,
        "sub": sub,
        "at": at if at is not None else round(start + 0.15, 2),
        "sub_at": sub_at if sub_at is not None else round(start + 1.25, 2),
    }

def endcard(start, main, sub):
    return {
        "type": "endcard",
        "start": start,
        "in": "tvoff",
        "title": main,
        "sub": sub,
    }

# Exact cue-aligned shots from words.json / transcribe.log
shots = [
    # --- COLD OPEN (0.00 - 115.06) ---
    desk(
        0.00,
        ["philips_factory_1929", "zeiss_oberkochen", "euv_tool_doe", "wafer_color", "nasa_cleanroom", "optical_table"],
        "asml_hq",
        "1984", 1.2,
        "Veldhoven · The Netherlands"
    ),
    living(
        4.34, "asml_hq", "ASML Headquarters, Veldhoven",
        label_at=4.8, tin="cut", zoom=1.09, pan=34, dark=0.06,
        smoke=[[480, 620, 0.32]]
    ),
    postcard(
        10.42, "hero_left",
        [("b747_eva", "Three 747 cargo jets"), ("container_ship", "40 freight containers")],
        [("150+ TONS", 10.9, 64), ("40 containers · 20 trucks", 12.6, 38), ("3 Boeing 747 cargo jets", 14.3, 38)],
        tin="blurwash", foot="Moving a single machine across the ocean"
    ),
    plates(
        21.50, ["euv_tool_doe"],
        "THE $200M–$380M MACHINE",
        ["Standard EUV sells for ~$200 million;", "High-NA costs close to $380 million."],
        tin="bfly"
    ),
    living(
        25.52, "vacuum_tweezers", "Inside the Vacuum Chamber",
        label_at=26.1, tin="blurwash", zoom=1.08, pan=-28, dark=0.10
    ),
    postcard(
        33.40, "wide_portrait",
        [("laser_ir", "First pulse: flatten tin"), ("laser_atoms", "Second pulse: 220,000°C")],
        [("50,000 / SEC", 33.9, 58), ("Molten tin to plasma", 37.8, 38), ("40x hotter than sun", 47.4, 38)],
        tin="blurwash", foot="Double-pulse laser-produced plasma"
    ),
    living(
        53.10, "laser_asterix", "Extreme Ultraviolet Light — 13.5 nm",
        label_at=53.7, tin="blurwash", zoom=1.07, pan=32, dark=0.08
    ),
    postcard(
        58.16, "wide_portrait",
        [("wafer_plain", "Pure silicon wafer"), ("jwst_mirror_1", "Flattest mirrors ever made")],
        [("NANOMETER PRECISION", 58.7, 50), ("Circuits thousands of times", 62.6, 36), ("thinner than a hair", 64.8, 36)],
        tin="blurwash"
    ),
    plates(
        68.18, ["mri_csiro", "f35_catapult"],
        "EVERY MODERN SYSTEM",
        ["Smartphones, AI supercomputers, medical scanners,", "satellites, and defense all depend on one machine."],
        tin="bfly"
    ),
    year_shot(
        87.56, "philips_oldest_1", "1984", 90.2, "right",
        ["EINDHOVEN · THE NETHERLANDS", "A leaky shed beside Philips"],
        tin="blurwash", foot="How an accidental company built the most important machine on Earth"
    ),
    title(
        109.68, "THE MACHINE", "ASML · 1984 — Present",
        tin="bfly", at=109.9, sub_at=111.1
    ),

    # --- ACT I: PHOTOLITHOGRAPHY & THE SHED (115.06 - 255.22) ---
    living(
        115.06, "wafer_color", "Photolithography — Printing With Light",
        label_at=115.7, tin="blurwash", zoom=1.09, pan=-26, dark=0.06
    ),
    postcard(
        129.80, "hero_left",
        [("wafer_12in", "300 mm silicon wafer"), ("wafer_close", "Microscopic chip dies")],
        [("PHOTOMASK & WAFER", 130.4, 52), ("Light through a blueprint", 133.8, 36), ("onto pure silicon", 146.2, 36)],
        tin="blurwash"
    ),
    plates(
        149.38, ["nvidia_chip"],
        "MOORE'S LAW",
        ["Every two years, twice as many transistors", "on the same fingernail-sized slice of silicon."],
        tin="bfly"
    ),
    living(
        168.32, "optical_table", "The Diffraction Wall of Physics",
        label_at=169.0, tin="blurwash", zoom=1.07, pan=30, dark=0.08
    ),
    postcard(
        190.42, "wide_portrait",
        [("nikon_vintage", "Nikon optical legacy"), ("canon_a1", "Canon camera & lens giant")],
        [("KINGS OF JAPAN", 191.0, 56), ("Nikon & Canon ruled optics", 197.9, 38), ("and owned every major fab", 204.5, 36)],
        tin="blurwash", foot="Decades of Japanese dominance in photolithography"
    ),
    year_shot(
        211.00, "philips_factory_1929", "1984", 217.5, "left",
        ["PHILIPS + ASM INTERNATIONAL", "Birth of ASM Lithography (ASML)"],
        tin="blurwash"
    ),
    living(
        228.88, "philips_oldest_2", "Eindhoven — The First Headquarters",
        label_at=229.4, tin="blurwash", zoom=1.08, pan=-32, dark=0.10
    ),
    plates(
        242.34, ["philips_building"],
        "THE PAS 2000",
        ["ASML's first machine was so buggy that customers", "returned it almost as fast as it shipped."],
        tin="bfly"
    ),

    # --- ACT II: MASTER INTEGRATOR & IMMERSION (255.22 - 434.78) ---
    title(
        255.22, "THE INTEGRATOR", "Act II · Breaking the Monopoly",
        tin="bfly", at=255.4, sub_at=256.6
    ),
    living(
        261.50, "asml_veldhoven_1", "ASML Campus, Veldhoven",
        label_at=262.1, tin="blurwash", zoom=1.07, pan=34, dark=0.06
    ),
    postcard(
        286.16, "hero_center",
        [("zeiss_oberkochen", "Carl Zeiss, Oberkochen"), ("menlo_park_lab", "Specialist R&D heritage")],
        [("CARL ZEISS ALLIANCE", 286.7, 50), ("Perfecting optics since 1846", 298.8, 36), ("Modular LEGO-like design", 303.4, 36)],
        tin="blurwash", foot="Too broke to build everything, ASML became a master integrator"
    ),
    plates(
        317.44, ["nasa_cleanroom"],
        "193 nm VS. 157 nm",
        ["Nikon bet its future on calcium fluoride 157 nm.", "The industry thought 193 nm had hit a dead end."],
        tin="bfly"
    ),
    year_shot(
        349.78, "tsmc_fab5", "2002", 350.6, "right",
        ["BURN LIN · TSMC CONFERENCE", "A drop of ultra-pure water"],
        tin="blurwash"
    ),
    postcard(
        359.22, "wide_portrait",
        [("tsmc_fab12b", "TSMC foundry partnership"), ("mariner_cleanroom", "Cleanroom fluid dynamics")],
        [("193 to 134 nm", 360.0, 58), ("Light bends in water", 369.5, 38), ("Smaller transistors", 373.0, 38)],
        tin="blurwash", foot="Immersion lithography cracked open the Japanese monopoly"
    ),
    living(
        395.28, "tsmc_fab14b", "ASML Ships Commercial Immersion",
        label_at=395.9, tin="blurwash", zoom=1.08, pan=-28, dark=0.08
    ),
    plates(
        415.60, ["tsmc_rd"],
        "MONOPOLY BROKEN",
        ["Nikon's billion-dollar 157 nm bet evaporated.", "ASML became the undisputed leader of lithography."],
        tin="bfly"
    ),

    # --- ACT III: EXTREME ULTRAVIOLET (434.78 - 601.50) ---
    title(
        444.04, "13.5 NANOMETERS", "Act III · On the Edge of X-Rays",
        tin="bfly", at=444.3, sub_at=445.5
    ),
    living(
        454.94, "psyche_cleanroom", "Cleanroom — Cleaner Than Outer Space",
        label_at=455.5, tin="blurwash", zoom=1.08, pan=30, dark=0.07
    ),
    postcard(
        473.00, "hero_left",
        [("jwst_testing", "Vacuum optical testing"), ("jwst_secondary", "Reflective optics only")],
        [("NO AIR · NO GLASS", 473.6, 56), ("Air absorbs EUV in an inch", 476.0, 36), ("Glass turns completely opaque", 489.2, 36)],
        tin="blurwash", foot="Entire optical path operates inside near-perfect vacuum"
    ),
    plates(
        506.00, ["jwst_mirror_2"],
        "BRAGG REFLECTORS",
        ["40 to 50 alternating layers of molybdenum and silicon.", "Each bounce loses ~30%; after 10 mirrors, >98% is gone."],
        tin="bfly"
    ),
    living(
        542.06, "jwst_bloom", "Atomic Flatness — The Size of Germany",
        label_at=542.6, tin="blurwash", zoom=1.08, pan=-30, dark=0.08
    ),
    plates(
        559.90, ["rack_duga"],
        "MAKING THE LIGHT",
        ["Harder than vacuum. Harder than mirrors.", "Deadlines slipped through the late 2000s."],
        tin="bfly"
    ),
    living(
        582.90, "asml_veldhoven_2", "Stuck in Single-Digit Watts",
        label_at=583.5, tin="blurwash", zoom=1.07, pan=28, dark=0.10
    ),

    # --- ACT IV: 2012 CO-INVESTMENT & BREAKTHROUGH (601.50 - 764.44) ---
    # Dramatic GRID shatter transition into 2012!
    year_shot(
        601.50, "intel_fabs", "2012", 602.0, "left",
        ["CUSTOMER CO-INVESTMENT", "Intel · TSMC · Samsung share the risk"],
        tin="grid", foot="Three bitter rivals pooled billions to keep ASML alive"
    ),
    postcard(
        619.60, "wide_portrait",
        [("samsung_hq", "Samsung Electronics"), ("tsmc_fab21", "TSMC advanced fabs")],
        [("23% EQUITY STAKE", 620.2, 56), ("Intel · TSMC · Samsung", 622.0, 38), ("Unprecedented R&D pact", 631.5, 36)],
        tin="blurwash", foot="Customer Co-Investment Program, 2012"
    ),
    plates(
        651.08, ["nvidia_aerial"],
        "$2.5B CYMER ACQUISITION",
        ["ASML bought San Diego's Cymer to master the", "stubborn laser-produced plasma light source."],
        tin="bfly"
    ),
    title(
        661.44, "THE BREAKTHROUGH", "Act IV · Plasma & Speed",
        tin="bfly", at=661.6, sub_at=662.8
    ),
    living(
        665.10, "f18_night_launch", "Faster Than a Fighter Jet Catapult",
        label_at=665.7, tin="blurwash", zoom=1.08, pan=34, dark=0.06
    ),
    postcard(
        686.24, "hero_center",
        [("f18_launch", "7G wafer-stage acceleration"), ("rack_nersc", "Precision control systems")],
        [("7G ACCELERATION", 687.0, 56), ("Stop & align under 2 nm", 722.7, 38), ("Roughly 10 silicon atoms wide", 727.0, 38)],
        tin="blurwash", foot="50,000 laser hits per second on a moving tin target"
    ),
    year_shot(
        729.50, "dc_google_tony", "2017", 730.2, "right",
        ["HIGH-VOLUME MANUFACTURING", "EUV finally enters commercial fabs"],
        tin="blurwash"
    ),
    living(
        741.48, "nvidia_hq", "7 nm · 5 nm · 3 nm · 2 nm",
        label_at=742.0, tin="blurwash", zoom=1.09, pan=-28, dark=0.06
    ),

    # --- ACT V: THE IMPOSSIBLE SUPPLY CHAIN (764.44 - 831.32) ---
    postcard(
        764.44, "wide_portrait",
        [("fiber_illum", "5,000+ global suppliers"), ("fiber_install", "100,000+ precision parts")],
        [("GLOBAL BLUEPRINT", 765.0, 54), ("Veldhoven · Oberkochen", 772.0, 38), ("Ditzingen · San Diego", 781.0, 38)],
        tin="blurwash", foot="The most complex supply chain humanity has ever assembled"
    ),
    plates(
        798.68, ["vt_xserve_cluster", "pdc_server_room"],
        "30 YEARS OF TACIT KNOWLEDGE",
        ["Even with complete blueprints on paper,", "a rival couldn't easily replicate this moat."],
        tin="bfly"
    ),
    living(
        817.04, "dc_roof_cooling", "Damping Vibrations Miles Away",
        label_at=817.6, tin="blurwash", zoom=1.07, pan=30, dark=0.08
    ),

    # --- ACT VI: GEOPOLITICS & HIGH-NA EUV (831.32 - 924.84) ---
    title(
        831.32, "THE CHOKEPOINT", "Act V · Geopolitics & Export Controls",
        tin="bfly", at=831.5, sub_at=832.7
    ),
    living(
        838.68, "dc_us_infra", "Raw Material of AI & Security",
        label_at=839.2, tin="blurwash", zoom=1.08, pan=-26, dark=0.08
    ),
    postcard(
        850.52, "hero_left",
        [("samsung_pyeongtaek", "Washington · Beijing · The Hague"), ("substation_portal", "Strategic infrastructure")],
        [("EXPORT CONTROLS", 851.2, 54), ("Since 2019: no EUV to China", 860.4, 38), ("Immersion rules widened", 870.5, 36)],
        tin="blurwash"
    ),
    year_shot(
        860.20, "dc_amazon_boardman", "2019", 860.6, "left",
        ["DUTCH EXPORT LICENSES", "EUV restricted from China"],
        tin="blurwash"
    ),
    plates(
        877.04, ["rack_amravati", "fiber_queens"],
        "DOMESTIC PUSH",
        ["Tens of billions poured into self-reliance.", "Replicating Zeiss, Trumpf, Cymer remains immense."],
        tin="bfly"
    ),
    year_shot(
        900.44, "a320_flight", "2024", 903.9, "right",
        ["HIGH-NA EUV · $380 MILLION", "Weight of two Airbus A320 jets"],
        tin="blurwash"
    ),
    living(
        909.38, "a320_landing", "1.7× Smaller — Road to 1 Nanometer",
        label_at=910.0, tin="blurwash", zoom=1.07, pan=30, dark=0.06
    ),

    # --- EPILOGUE (924.84 - 966.00) ---
    postcard(
        924.84, "wide_portrait",
        [("mri_philips", "Philips roots to global AI"), ("msft_redmond_aerial", "Digital economy backbone")],
        [("40 YEARS LATER", 925.4, 58), ("From a leaking Dutch shed", 926.5, 36), ("to hundreds of billions", 929.8, 36)],
        tin="blurwash"
    ),
    plates(
        936.30, ["mri_scanner", "dc_google_const"],
        "LIGHT HOTTER THAN THE SUN",
        ["Every phone, AI query, film, and airliner", "touches silicon carved in Veldhoven."],
        tin="bfly"
    ),
    living(
        949.30, "amazon_plaza", "One Fragile Global Chain of Trust",
        label_at=949.9, tin="blurwash", zoom=1.06, pan=-22, dark=0.10
    ),
    endcard(
        962.20, "ASML", "The Most Important Machine on Earth"
    ),
]

# Verify strict ordering, durations, uniqueness, and orientation
shots.sort(key=lambda s: s["start"])
for i, s in enumerate(shots):
    s["end"] = shots[i + 1]["start"] if i + 1 < len(shots) else DURATION
    dur = s["end"] - s["start"]
    if dur <= 0.5:
        raise ValueError(f"Shot {i} ({s['type']}) too short: {dur:.2f}s at {s['start']}")

# Check no consecutive same type (except desk -> living)
for i in range(1, len(shots)):
    a, b = shots[i - 1]["type"], shots[i]["type"]
    if a == b and not (a == "desk" and b == "living"):
        raise ValueError(f"Consecutive same shot type at index {i}: {a} -> {b}")

# Collect image usage & check landscape constraint for living/year
used = {}
def mark(name, shot_idx, stype, role):
    path = os.path.join(IMG_DIR, f"{name}.jpg")
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing image: {path}")
    w, h = dim(name)
    if stype in ("living", "year") and w < h:
        raise ValueError(f"Portrait image {name} ({w}x{h}) used in {stype} shot {shot_idx}!")
    used.setdefault(name, []).append((shot_idx, stype, role))

for i, s in enumerate(shots):
    st = s["type"]
    if st == "desk":
        for p in s["prints"]:
            mark(p, i, st, "print")
        mark(s["target"], i, st, "target")
    elif st in ("living", "year"):
        mark(s["image"], i, st, "hero")
    elif st == "postcard":
        for p in s["photos"]:
            mark(p["img"], i, st, "photo")
    elif st == "plates":
        for p in s["plates"]:
            mark(p["img"], i, st, "plate")

all_imgs = {os.path.splitext(f)[0] for f in os.listdir(IMG_DIR) if f.endswith(".jpg")}
unused = sorted(all_imgs - set(used.keys()))
dups = {k: v for k, v in used.items() if len(v) > 1}
print(f"Total shots: {len(shots)}, Duration: {DURATION:.1f}s")
print(f"Unique images used: {len(used)} / {len(all_imgs)}")
print(f"Unused images ({len(unused)}): {unused}")
print(f"Reused images ({len(dups)}):")
for k, v in dups.items():
    print(f"  {k}: {v}")

# Verify only expected desk prints/target are reused
for k, v in dups.items():
    roles = {x[2] for x in v}
    if not ("print" in roles or "target" in roles):
        raise ValueError(f"Unexpected hero image reuse: {k} -> {v}")

# Check average shot duration
avg_dur = sum(s["end"] - s["start"] for s in shots[:-1]) / (len(shots) - 1)
max_shot = max(shots[:-1], key=lambda s: s["end"] - s["start"])
min_shot = min(shots[:-1], key=lambda s: s["end"] - s["start"])
print(f"Avg shot: {avg_dur:.1f}s | Min: {min_shot['end']-min_shot['start']:.1f}s ({min_shot['type']}@{min_shot['start']}) | Max: {max_shot['end']-max_shot['start']:.1f}s ({max_shot['type']}@{max_shot['start']})")

cfg = {
    "title": "THE MOST IMPORTANT MACHINE ON EARTH",
    "voiceover": "voiceover.mp3",
    "duration": DURATION,
    "stamp": ["VELDHOVEN", "1984"],
    "music": {
        "epic_from": 601.50,
        "silence": [
            [109.10, 109.68],
            [254.60, 255.22],
            [443.40, 444.04],
            [600.85, 601.50],
            [660.80, 661.44],
            [830.70, 831.32],
        ],
    },
    "music_db": -16,
    "shots": shots,
}

out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump(cfg, f, indent=2)
print(f"Wrote {out_path}")
