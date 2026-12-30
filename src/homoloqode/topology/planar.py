"""This module builds a geometry builder. It follows the conventions estabilished in docs.planar_conventions.md """

from __future__ import annotations

from dataclasses import dataclass

from homoloqode.topology.cell_complex import (
    CellComplex2D,
    Edge,
    Face,
    OrientedEdge,
    Vertex,
)


def _vertex_id(x: int, y: int) -> str:
    return f"v[{x},{y}]"


def _horizontal_id(x: int, y: int) -> str:
    return f"e_h[{x},{y}]"


def _vertical_id(x: int, y: int) -> str:
    return f"e_v[{x},{y}]"


def _face_id(x: int, y: int) -> str:
    return f"f[{x},{y}]"


@dataclass(frozen=True, slots=True)
class PlanarBoundary:
    """A named side of the planar patch with its ambient vertices and edges."""

    id: str
    kind: str
    vertex_ids: tuple[str, ...]
    edge_ids: tuple[str, ...]

    def __post_init__(self) -> None:
        if self.kind not in ("rough", "smooth"):
            raise ValueError("Boundary kind must be 'rough' or 'smooth'.")
       
@dataclass(frozen=True, slots=True)
class PlanarGeometry:
    """ This will contain both a chain complex and a PlanarBoundary object """

    cell_complex: CellComplex2D
    boundaries: tuple[PlanarBoundary, ...]

   


def build_planar_geometry(distance: int) -> PlanarGeometry:
    """Construct a ``distance x distance`` square cellulation of the plane.

    Coordinates are interpreted modulo ``distance``. Horizontal edges point in the
    positive x direction and vertical edges in the positive y direction.
    """

    if not isinstance(distance, int) or isinstance(distance, bool) or distance < 2:
        raise ValueError("Planar code distance must be an integer of at least 2.")

    vertices = tuple(
        Vertex(_vertex_id(x, y), coordinates=(x, y))
        for y in range(distance + 1)
        for x in range(distance)
    )
    horizontal_edges = tuple(
        Edge(
            _horizontal_id(x, y),
            source=_vertex_id(x, y),
            target=_vertex_id(x + 1, y),
        )
        for y in range(distance + 1)
        for x in range(distance - 1)
    )
    vertical_edges = tuple(
        Edge(
            _vertical_id(x, y),
            source=_vertex_id(x, y),
            target=_vertex_id(x, y + 1),
        )
        for y in range(distance)
        for x in range(distance)
    )
    faces = tuple(
        Face(
            id=_face_id(x, y),
            boundary=(
                OrientedEdge(_horizontal_id(x, y), orientation=+1),
                OrientedEdge(_vertical_id(x + 1, y), orientation=+1),
                OrientedEdge(_horizontal_id(x, y + 1), orientation=-1),
                OrientedEdge(_vertical_id(x, y), orientation=-1),
            ),
        )
        for y in range(distance)
        for x in range(distance - 1)
    )
    cell_complex = CellComplex2D(
        vertices=vertices,
        edges=horizontal_edges + vertical_edges,
        faces=faces,
    )

    bottom_vertices = tuple(_vertex_id(x, 0) for x in range(distance))
    bottom_edges = tuple(_horizontal_id(x, 0) for x in range(distance - 1))
    top_vertices = tuple(_vertex_id(x, distance) for x in range(distance))
    top_edges = tuple(_horizontal_id(x, distance) for x in range(distance - 1))
    left_vertices = tuple(_vertex_id(0, y) for y in range(distance + 1))
    left_edges = tuple(_vertical_id(0, y) for y in range(distance))
    right_vertices = tuple(_vertex_id(distance - 1, y) for y in range(distance + 1))
    right_edges = tuple(_vertical_id(distance - 1, y) for y in range(distance))

    bottom = PlanarBoundary(
        id="bottom", kind="rough", vertex_ids=bottom_vertices, edge_ids=bottom_edges
    )
    top = PlanarBoundary(
        id="top", kind="rough", vertex_ids=top_vertices, edge_ids=top_edges
    )
    left = PlanarBoundary(
        id="left", kind="smooth", vertex_ids=left_vertices, edge_ids=left_edges
    )
    right = PlanarBoundary(
        id="right", kind="smooth", vertex_ids=right_vertices, edge_ids=right_edges
    )

    rough = (bottom, top)
    smooth = (left, right)

    return PlanarGeometry(cell_complex=cell_complex, boundaries=rough + smooth)
