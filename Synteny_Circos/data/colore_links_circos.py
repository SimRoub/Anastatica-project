#!/usr/bin/env python3

from collections import defaultdict

# ----------------- PARAMETERS -----------------
HIGHLIGHTS_FILE = "../Anastatica_Highlights_filled.txt"
LINKS_FILE = "Anastatica_multi-copy_links.txt"
OUT_FILE = "colored.links"

MIN_OVERLAP = 0.8          
IGNORE_COLORS = {"black", "grey"}
LIGHT_SUFFIX = "_light"
CONFLICT_COLOR = "grey_a2"
Z_VALUE = 27
# ---------------------------------------------


def load_highlights(path):
    highlights = defaultdict(list)

    with open(path) as f:
        for line in f:
            if not line.strip():
                continue
            chrom, start, end, color = line.strip().split()
            color = color.replace("fill_color=", "")
            highlights[chrom].append(
                (int(start), int(end), color)
            )

    return highlights


def overlap_len(a_start, a_end, b_start, b_end):
    return max(0, min(a_end, b_end) - max(a_start, b_start))


def best_block(chrom, start, end, highlights):
    """
    Returns (color, overlap_fraction) for the best matching highlight block
    """
    best_color = None
    best_frac = 0.0
    length = end - start

    for hstart, hend, color in highlights.get(chrom, []):
        ov = overlap_len(start, end, hstart, hend)
        if ov == 0:
            continue
        frac = ov / length
        if frac > best_frac:
            best_frac = frac
            best_color = color

    return best_color, best_frac


def main():
    highlights = load_highlights(HIGHLIGHTS_FILE)

    with open(LINKS_FILE) as links, open(OUT_FILE, "w") as out:
        for line in links:
            if not line.strip():
                continue

            c1, s1, e1, c2, s2, e2 = line.strip().split()
            s1, e1, s2, e2 = map(int, (s1, e1, s2, e2))

            col1, frac1 = best_block(c1, s1, e1, highlights)
            col2, frac2 = best_block(c2, s2, e2, highlights)

            if frac1 < MIN_OVERLAP or frac2 < MIN_OVERLAP:
                continue

            if col1 in IGNORE_COLORS or col2 in IGNORE_COLORS:
                continue

            if col1 == col2:
                color = f"{col1}{LIGHT_SUFFIX}"
            else:
                color = CONFLICT_COLOR

            out.write(
                f"{c1} {s1} {e1} {c2} {s2} {e2} "
                f"color={color},z={Z_VALUE}\n"
            )


if __name__ == "__main__":
    main()