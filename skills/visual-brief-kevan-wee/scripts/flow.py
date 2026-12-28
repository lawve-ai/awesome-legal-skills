import textwrap
from html import escape
from typing import Any

BOX_WIDTH = 210
GAP_X = 34
GAP_Y = 74
LINE_HEIGHT = 17
STEP_SECONDS = 0.9
Point = tuple[float, float]


class FlowError(Exception):
    pass


def ranks(steps: list[str], links: list[dict[str, Any]]) -> dict[str, int]:
    rank = dict.fromkeys(steps, 0)
    for _ in steps:
        moved = False
        for link in links:
            if rank[link["to"]] <= rank[link["from"]]:
                rank[link["to"]] = rank[link["from"]] + 1
                moved = True
        if not moved:
            return rank
    raise FlowError("The flow loops back on itself. End the loop in a 'stop' step that says where to resume.")


def routes(rank: dict[str, int], links: list[dict[str, Any]]) -> tuple[list[list[str]], list[list[str]]]:
    rows: list[list[str]] = [[] for _ in range(max(rank.values()) + 1)]
    for step, level in rank.items():
        rows[level].append(step)
    paths = []
    for number, link in enumerate(links):
        between = range(rank[link["from"]] + 1, rank[link["to"]])
        waypoints = [f"{number}/{level}" for level in between]
        for level, waypoint in zip(between, waypoints, strict=True):
            rows[level].append(waypoint)
        paths.append([link["from"], *waypoints, link["to"]])
    parents: dict[str, list[str]] = {}
    for path in paths:
        for parent, child in zip(path, path[1:], strict=False):
            parents.setdefault(child, []).append(parent)
    for above, row in zip(rows, rows[1:], strict=False):
        place = {name: index / len(above) for index, name in enumerate(above)}
        row.sort(key=lambda name: sum(place[parent] for parent in parents[name]) / len(parents[name]))
    return rows, paths


def box(step: dict[str, Any], x: float, y: float, height: float) -> str:
    label = textwrap.wrap(step["label"], 25)
    lines = [f'<tspan class="flow-label">{escape(line)}</tspan>' for line in label]
    lines += [f"<tspan>{escape(line)}</tspan>" for line in textwrap.wrap(step.get("detail", ""), 30)]
    text = "".join(
        line.replace("<tspan", f'<tspan x="{x:.0f}" y="{y + 25 + index * LINE_HEIGHT:.0f}"', 1)
        for index, line in enumerate(lines)
    )
    left = x - BOX_WIDTH / 2
    return (
        f'<g class="flow-{step["kind"]}"><rect x="{left:.0f}" y="{y:.0f}" width="{BOX_WIDTH}" '
        f'height="{height:.0f}" rx="{24 if step["kind"] in {"start", "end"} else 7}"/><text>{text}</text></g>'
    )


def height_of(step: dict[str, Any]) -> float:
    lines = len(textwrap.wrap(step["label"], 25)) + len(textwrap.wrap(step.get("detail", ""), 30))
    return 24 + lines * LINE_HEIGHT


def curve(points: list[Point]) -> str:
    path = f"M{points[0][0]:.0f} {points[0][1]:.0f}"
    for (x1, y1), (x2, y2) in zip(points, points[1:], strict=False):
        middle = (y1 + y2) / 2
        path += f" C{x1:.0f} {middle:.0f} {x2:.0f} {middle:.0f} {x2:.0f} {y2:.0f}"
    return path


def moving_dot(path: str, level: int, levels: int) -> str:
    cycle = (levels + 1) * STEP_SECONDS
    start, end = level / (levels + 1), (level + 1) / (levels + 1)
    times = f"0;{start:.3f};{end:.3f};1"
    return (
        f'<circle class="flow-dot" r="5" opacity="0">'
        f'<animateMotion dur="{cycle:.1f}s" repeatCount="indefinite" calcMode="linear" '
        f'keyTimes="{times}" keyPoints="0;0;1;1" path="{path}"/>'
        f'<animate attributeName="opacity" dur="{cycle:.1f}s" repeatCount="indefinite" calcMode="discrete" '
        f'keyTimes="0;{start:.3f};{end:.3f}" values="0;1;0"/></circle>'
    )


def draw_flow(title: str, steps: list[dict[str, Any]], links: list[dict[str, Any]]) -> str:
    by_name = {step["id"]: step for step in steps}
    if len(by_name) != len(steps):
        raise FlowError("Two steps in the flow have the same id.")
    unknown = {link[end] for link in links for end in ("from", "to")} - by_name.keys()
    if unknown:
        raise FlowError(f"The flow links to steps that do not exist: {', '.join(sorted(unknown))}")
    unlinked = by_name.keys() - {link[end] for link in links for end in ("from", "to")}
    if unlinked:
        raise FlowError(f"These steps are not linked to anything: {', '.join(sorted(unlinked))}")
    rank = ranks(list(by_name), links)
    rows, paths = routes(rank, links)
    width = max(len(row) for row in rows) * (BOX_WIDTH + GAP_X) + GAP_X
    position: dict[str, Point] = {}
    height = {name: height_of(step) for name, step in by_name.items()}
    top = 14.0
    for row in rows:
        tallest = max(height.get(name, 0) for name in row)
        first = width / 2 - (len(row) - 1) * (BOX_WIDTH + GAP_X) / 2
        for index, name in enumerate(row):
            position[name] = (first + index * (BOX_WIDTH + GAP_X), top)
            height.setdefault(name, tallest)
        top += tallest + GAP_Y
    drawn = []
    for link, path in zip(links, paths, strict=True):
        points: list[Point] = []
        for name in path:
            x, y = position[name]
            points += [(x, y), (x, y + height[name])]
        line = curve(points[1:-1])
        drawn.append(f'<path class="flow-line" d="{line}" marker-end="url(#arrow)"/>')
        drawn.append(moving_dot(line, rank[link["from"]], len(rows) - 1))
        if link.get("label"):
            (x1, y1), (x2, y2) = points[1], points[2]
            x, y = x1 + (x2 - x1) * 0.62, y1 + (y2 - y1) * 0.6
            half = len(link["label"]) * 3.7 + 9
            drawn.append(
                f'<g class="flow-note"><rect x="{x - half:.0f}" y="{y - 11:.0f}" width="{half * 2:.0f}" '
                f'height="21" rx="10"/><text x="{x:.0f}" y="{y + 4:.0f}">{escape(link["label"])}</text></g>'
            )
    boxes = [box(step, *position[name], height[name]) for name, step in by_name.items()]
    total = top - GAP_Y + 14
    return (
        f'<div class="scroll"><svg class="flow" viewBox="0 0 {width:.0f} {total:.0f}" '
        f'style="max-width:{width:.0f}px;min-width:{min(width, 620):.0f}px" role="img" '
        f'aria-label="{escape(title)}">'
        '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        'orient="auto"><path d="M0 0L10 5L0 10z"/></marker></defs>'
        f"{''.join(drawn)}{''.join(boxes)}</svg></div>"
    )
