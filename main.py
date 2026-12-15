"""One Formula, Same Face: write the reusable image recipe to /output/entry.txt."""
import os

ENTRY = """LOCK (verbatim): Nek Sari Wulandari, 58, Indonesian ex-lighthouse keeper; silver bun high, tilted left; one brass hoop, left ear only; mole under right cheekbone; left dimple; gap-toothed half-smile; heavy brows.
STYLE/LIGHT LOCK: cyanotype, Prussian blue #1B3A6B on paper-white, hand-tint ochre #C98A2D + vermilion #C73E2C only, paper grain; overcast north window, camera-left 45°, soft 2:1, 6500K, no hard shadow.
TEMPLATE: [LOCK]+[STYLE/LIGHT]+SCENE:[ ] ACTION:[one verb] HUE:[ochre|vermilion|indigo]; swap only these 3, rest byte-identical. NEGATIVE: younger, symmetric bun, 2nd earring, moved mole, sunset, extra colours.
SCENES: 1) dawn fish market/weighing fish/ochre. 2) storm ferry deck/gripping rail, scarf flying/vermilion. 3) bare studio/holding lamp/indigo.
CALIBRATE: neutral ID frame first; compare beside it; one slot per regen. QC FAIL->REDO: likeness (bun side, hoop count, mole side, tooth gap) re-paste LOCK; light restore left/2:1/6500K; palette strip 4th hue, re-tint.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
