from operation_skyshield.collision import (
    circle_circle_overlap,
    circle_rect_overlap,
    crosses_horizontal_line,
    directed_crosses_x,
    rect_rect_overlap,
    segment_intersects_x_corridor,
)
from operation_skyshield.fixed import CircleQ, RectQ


def test_inclusive_overlap_edges() -> None:
    assert rect_rect_overlap(RectQ(0, 10, 0, 10), RectQ(10, 20, 10, 20))
    assert circle_circle_overlap(CircleQ(0, 0, 6), CircleQ(12, 0, 6))
    assert not circle_circle_overlap(CircleQ(0, 0, 6), CircleQ(13, 0, 6))
    assert circle_rect_overlap(CircleQ(13, 5, 3), RectQ(0, 10, 0, 10))
    assert not circle_rect_overlap(CircleQ(14, 5, 3), RectQ(0, 10, 0, 10))


def test_crossings_are_inclusive_and_directional() -> None:
    assert crosses_horizontal_line(9, 10, 10)
    assert not crosses_horizontal_line(10, 11, 10)
    assert directed_crosses_x(9, 10, 10)
    assert directed_crosses_x(11, 10, 10)
    assert not directed_crosses_x(9, 9, 10)
    assert segment_intersects_x_corridor(0, 20, 10, 15)
    assert segment_intersects_x_corridor(20, 0, 10, 15)
