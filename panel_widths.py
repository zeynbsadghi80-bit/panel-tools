#!/usr/bin/env python3
"""
Simple script: define a list of panel widths and categorize them.
Categories:
- small: width < 400
- medium: 400 <= width < 800
- large: width >= 800
"""
from collections import defaultdict

DEFAULT_THRESHOLDS = (400, 800)

def categorize_width(width, thresholds=DEFAULT_THRESHOLDS):
    """Return category name for a single width."""
    small_th, medium_th = thresholds
    if width < small_th:
        return "small"
    if width < medium_th:
        return "medium"
    return "large"

def categorize_list(widths, thresholds=DEFAULT_THRESHOLDS):
    """Categorize a list of widths into a dict of lists."""
    result = defaultdict(list)
    for w in widths:
        result[categorize_width(w, thresholds)].append(w)
    return dict(result)


def calculate_areas(widths, heights, allow_broadcast=True):
    """Calculate panel areas from lists of widths and heights.

    Behavior:
    - If `widths` and `heights` have the same length, return pairwise areas.
    - If one list has length 1 and `allow_broadcast` is True, broadcast that value.
    - Otherwise raise ValueError.
    """
    if not widths or not heights:
        return []

    lw, lh = len(widths), len(heights)
    if lw == lh:
        return [w * h for w, h in zip(widths, heights)]

    if allow_broadcast:
        if lw == 1:
            return [widths[0] * h for h in heights]
        if lh == 1:
            return [w * heights[0] for w in widths]

    raise ValueError("`widths` and `heights` must have same length or one must be length 1 to broadcast")


def assign_ids_by_columns(count, ncols, start_index=1):
    """Assign IDs to `count` panels laid out in rows with `ncols` columns.

    IDs use 1-based row/column indexing in the format `R{row}C{col}`.
    Returns a list of ID strings length `count`.
    """
    if ncols < 1:
        raise ValueError("ncols must be >= 1")
    ids = []
    for i in range(count):
        row = (i // ncols) + start_index
        col = (i % ncols) + start_index
        ids.append(f"R{row}C{col}")
    return ids


def grid_info(widths, heights=None, ncols=3, start_index=1):
    """Return a list of dicts with `id`, `width`, optional `height`, and optional `area`.

    - If `heights` is provided it will be used pairwise or broadcasted via `calculate_areas`.
    - `ncols` controls how IDs are assigned across rows.
    """
    count = len(widths)
    ids = assign_ids_by_columns(count, ncols, start_index=start_index)
    if heights is None:
        rows = [{"id": id_, "width": w} for id_, w in zip(ids, widths)]
        return rows

    areas = calculate_areas(widths, heights)
    rows = []
    for id_, w, h, a in zip(ids, widths, (heights if len(heights) == len(widths) else [heights[0]] * count), areas):
        rows.append({"id": id_, "width": w, "height": h, "area": a})
    return rows

if __name__ == "__main__":
    sample = [120, 320, 375, 480, 640, 767, 800, 1024, 1280]
    categorized = categorize_list(sample)
    for cat in ("small","medium","large"):
        print(f"{cat}: {categorized.get(cat, [])}")

    # sample heights and area calculation
    heights = [200, 250, 300, 350, 400, 420, 450, 500, 600]
    areas = calculate_areas(sample, heights)
    print("\nAreas (pairwise):")
    for w, h, a in zip(sample, heights, areas):
        print(f"{w} x {h} -> {a}")

    # example broadcasting: single height for all widths
    single_height = [300]
    areas_broadcast = calculate_areas(sample, single_height)
    print("\nAreas with height=300 (broadcast):")
    print(areas_broadcast)

    # assign IDs assuming a fixed number of columns
    ncols = 3
    ids = assign_ids_by_columns(len(sample), ncols)
    print("\nAssigned IDs (ncols=3):")
    for id_, w in zip(ids, sample):
        print(f"{id_}: width={w}")

    # full grid info including area
    grid = grid_info(sample, heights, ncols=ncols)
    print("\nGrid info (id, width, height, area):")
    for item in grid:
        print(item)
