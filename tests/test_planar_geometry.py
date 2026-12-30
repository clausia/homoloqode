import numpy as np
import pytest

from homoloqode.algebra import matmul
from homoloqode.topology.planar import PlanarBoundary, build_planar_geometry


@pytest.mark.parametrize(
    ("distance", "v_e_f"),
    [
        (2, (6, 7, 2)),
        (3, (12, 17, 6)),
    ],
)
def test_build_planar_geometry(distance:int, v_e_f:tuple[int,int,int])->None:
    cell_complex_=build_planar_geometry(distance).cell_complex
    assert (len(cell_complex_.vertices), len(cell_complex_.edges), len(cell_complex_.faces)) == v_e_f


def test_planar_cell_order_for_distance_two() -> None:
    complex_ = build_planar_geometry(2).cell_complex

    assert complex_.vertex_ids == (
        "v[0,0]",
        "v[1,0]",
        "v[0,1]",
        "v[1,1]",
        "v[0,2]",
        "v[1,2]",
    )
    assert complex_.edge_ids == (
        "e_h[0,0]",
        "e_h[0,1]",
        "e_h[0,2]",
        "e_v[0,0]",
        "e_v[1,0]",
        "e_v[0,1]",
        "e_v[1,1]",
    )
    assert complex_.face_ids == ("f[0,0]", "f[0,1]")


def test_planar_vertex_coordinates_are_integer_grid_points() -> None:
    complex_ = build_planar_geometry(3).cell_complex

    for vertex in complex_.vertices:
        x, y = vertex.coordinates
        assert vertex.id == f"v[{x},{y}]"
        assert isinstance(x, int) and isinstance(y, int)


def test_planar_edge_directions_and_face_walk() -> None:
    complex_ = build_planar_geometry(2).cell_complex
    edges = {edge.id: edge for edge in complex_.edges}
    face = complex_.faces[0]

    assert (edges["e_h[0,1]"].source, edges["e_h[0,1]"].target) == ("v[0,1]", "v[1,1]")
    assert (edges["e_v[1,0]"].source, edges["e_v[1,0]"].target) == ("v[1,0]", "v[1,1]")
    assert face.id == "f[0,0]"
    assert [(ref.edge_id, ref.orientation) for ref in face.boundary] == [
        ("e_h[0,0]", 1),
        ("e_v[1,0]", 1),
        ("e_h[0,1]", -1),
        ("e_v[0,0]", -1),
    ]


@pytest.mark.parametrize("distance", [2, 3])
def test_planar_boundary_maps_form_chain_complex(distance: int) -> None:
    d1, d2 = build_planar_geometry(distance).cell_complex.boundary_matrices()

    assert not np.any(matmul(d1, d2))


def test_planar_side_records_for_distance_two() -> None:
    boundaries = build_planar_geometry(2).boundaries

    assert [b.id for b in boundaries] == ["bottom", "top", "left", "right"]
    assert [b.kind for b in boundaries] == ["rough", "rough", "smooth", "smooth"]
    assert boundaries[0].vertex_ids == ("v[0,0]", "v[1,0]")
    assert boundaries[0].edge_ids == ("e_h[0,0]",)
    assert boundaries[1].vertex_ids == ("v[0,2]", "v[1,2]")
    assert boundaries[1].edge_ids == ("e_h[0,2]",)
    assert boundaries[2].vertex_ids == ("v[0,0]", "v[0,1]", "v[0,2]")
    assert boundaries[2].edge_ids == ("e_v[0,0]", "e_v[0,1]")
    assert boundaries[3].vertex_ids == ("v[1,0]", "v[1,1]", "v[1,2]")
    assert boundaries[3].edge_ids == ("e_v[1,0]", "e_v[1,1]")


@pytest.mark.parametrize("distance", [2, 3])
def test_planar_side_sizes(distance: int) -> None:
    bottom, top, left, right = build_planar_geometry(distance).boundaries

    for side in (bottom, top):
        assert (len(side.vertex_ids), len(side.edge_ids)) == (distance, distance - 1)
    for side in (left, right):
        assert (len(side.vertex_ids), len(side.edge_ids)) == (distance + 1, distance)


@pytest.mark.parametrize("distance", [2, 3])
def test_corners_appear_in_both_incident_sides(distance: int) -> None:
    bottom, top, left, right = build_planar_geometry(distance).boundaries
    last = distance - 1

    assert set(bottom.vertex_ids) & set(left.vertex_ids) == {"v[0,0]"}
    assert set(bottom.vertex_ids) & set(right.vertex_ids) == {f"v[{last},0]"}
    assert set(top.vertex_ids) & set(left.vertex_ids) == {f"v[0,{distance}]"}
    assert set(top.vertex_ids) & set(right.vertex_ids) == {f"v[{last},{distance}]"}


@pytest.mark.parametrize("distance", [2, 3])
def test_side_cells_belong_to_the_complex_in_grid_order(distance: int) -> None:
    geometry = build_planar_geometry(distance)
    vertex_order = geometry.cell_complex.vertex_ids
    edge_order = geometry.cell_complex.edge_ids

    for side in geometry.boundaries:
        positions = [vertex_order.index(label) for label in side.vertex_ids]
        assert positions == sorted(positions)
        positions = [edge_order.index(label) for label in side.edge_ids]
        assert positions == sorted(positions)


@pytest.mark.parametrize("distance", [1, 0, -2, True, 2.0, "3"])
def test_planar_distance_must_be_an_integer_of_at_least_two(distance: object) -> None:
    with pytest.raises(ValueError, match="at least 2"):
        build_planar_geometry(distance)


def test_boundary_kind_must_be_rough_or_smooth() -> None:
    with pytest.raises(ValueError, match="rough' or 'smooth"):
        PlanarBoundary(id="bottom", kind="wavy", vertex_ids=(), edge_ids=())