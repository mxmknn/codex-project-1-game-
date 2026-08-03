"""Pure inclusive collision and crossing predicates."""

from __future__ import annotations

from .fixed import CircleQ, RectQ, require_int


def rect_rect_overlap(left: RectQ, right: RectQ) -> bool:
    return (
        left.min_x_q <= right.max_x_q
        and right.min_x_q <= left.max_x_q
        and left.min_y_q <= right.max_y_q
        and right.min_y_q <= left.max_y_q
    )


def circle_circle_overlap(left: CircleQ, right: CircleQ) -> bool:
    dx = left.x_q - right.x_q
    dy = left.y_q - right.y_q
    radius = left.radius_q + right.radius_q
    return dx * dx + dy * dy <= radius * radius


def circle_rect_overlap(circle: CircleQ, rect: RectQ) -> bool:
    closest_x = min(max(circle.x_q, rect.min_x_q), rect.max_x_q)
    closest_y = min(max(circle.y_q, rect.min_y_q), rect.max_y_q)
    dx = circle.x_q - closest_x
    dy = circle.y_q - closest_y
    return dx * dx + dy * dy <= circle.radius_q * circle.radius_q


def crosses_horizontal_line(previous_bottom_q: int, current_bottom_q: int, line_q: int) -> bool:
    require_int(previous_bottom_q, "previous_bottom_q")
    require_int(current_bottom_q, "current_bottom_q")
    require_int(line_q, "line_q")
    return previous_bottom_q < line_q <= current_bottom_q


def directed_crosses_x(previous_x_q: int, current_x_q: int, target_x_q: int) -> bool:
    require_int(previous_x_q, "previous_x_q")
    require_int(current_x_q, "current_x_q")
    require_int(target_x_q, "target_x_q")
    if current_x_q >= previous_x_q:
        return previous_x_q < target_x_q <= current_x_q
    return current_x_q <= target_x_q < previous_x_q


def segment_intersects_x_corridor(previous_x_q: int, current_x_q: int, minimum_x_q: int, maximum_x_q: int) -> bool:
    for value, name in ((previous_x_q, "previous_x_q"), (current_x_q, "current_x_q"), (minimum_x_q, "minimum_x_q"), (maximum_x_q, "maximum_x_q")):
        require_int(value, name)
    if minimum_x_q > maximum_x_q:
        raise ValueError("corridor bounds are reversed")
    segment_min = min(previous_x_q, current_x_q)
    segment_max = max(previous_x_q, current_x_q)
    return segment_min <= maximum_x_q and minimum_x_q <= segment_max


def fully_outside_viewport(rect: RectQ, width_q: int, height_q: int) -> bool:
    require_int(width_q, "width_q", minimum=1)
    require_int(height_q, "height_q", minimum=1)
    return rect.max_x_q < 0 or rect.min_x_q >= width_q or rect.max_y_q < 0 or rect.min_y_q >= height_q
