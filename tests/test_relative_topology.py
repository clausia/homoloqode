"""Tests for relative binary chain complexes."""

from __future__ import annotations

import inspect

import numpy as np
import pytest

from homoloqode import (
    CSSDistance,
    CellComplex2D,
    ChainComplex2D,
    Edge,
    Face,
    OrientedEdge,
    Vertex,
    exact_distance,
    square_toric_complex,
)
from homoloqode.algebra import matmul
from homoloqode.topology import relative as relative_module
from homoloqode.topology.relative import relative_chain_complex


def _single_square_complex() -> CellComplex2D:
    """Build one unit square with ordered vertices, edges, and one face."""

    vertices = (
        Vertex("v00", (0.0, 0.0)),
        Vertex("v10", (1.0, 0.0)),
        Vertex("v01", (0.0, 1.0)),
        Vertex("v11", (1.0, 1.0)),
    )
    edges = (
        Edge("eh0", "v00", "v10"),
        Edge("eh1", "v01", "v11"),
        Edge("ev0", "v00", "v01"),
        Edge("ev1", "v10", "v11"),
    )
    faces = (
        Face(
            "f0",
            (
                OrientedEdge("eh0", +1),
                OrientedEdge("ev1", +1),
                OrientedEdge("eh1", -1),
                OrientedEdge("ev0", -1),
            ),
        ),
    )
    return CellComplex2D(vertices=vertices, edges=edges, faces=faces)


def _distance_two_planar_ambient() -> CellComplex2D:
    """Hand-built ambient disk for the d=2 planar convention in docs."""

    vertices = (
        Vertex("v[0,0]", (0.0, 0.0)),
        Vertex("v[1,0]", (1.0, 0.0)),
        Vertex("v[0,1]", (0.0, 1.0)),
        Vertex("v[1,1]", (1.0, 1.0)),
        Vertex("v[0,2]", (0.0, 2.0)),
        Vertex("v[1,2]", (1.0, 2.0)),
    )
    edges = (
        Edge("e_h[0,0]", "v[0,0]", "v[1,0]"),
        Edge("e_h[0,1]", "v[0,1]", "v[1,1]"),
        Edge("e_h[0,2]", "v[0,2]", "v[1,2]"),
        Edge("e_v[0,0]", "v[0,0]", "v[0,1]"),
        Edge("e_v[1,0]", "v[1,0]", "v[1,1]"),
        Edge("e_v[0,1]", "v[0,1]", "v[0,2]"),
        Edge("e_v[1,1]", "v[1,1]", "v[1,2]"),
    )
    faces = (
        Face(
            "f[0,0]",
            (
                OrientedEdge("e_h[0,0]", +1),
                OrientedEdge("e_v[1,0]", +1),
                OrientedEdge("e_h[0,1]", -1),
                OrientedEdge("e_v[0,0]", -1),
            ),
        ),
        Face(
            "f[0,1]",
            (
                OrientedEdge("e_h[0,1]", +1),
                OrientedEdge("e_v[1,1]", +1),
                OrientedEdge("e_h[0,2]", -1),
                OrientedEdge("e_v[0,1]", -1),
            ),
        ),
    )
    return CellComplex2D(vertices=vertices, edges=edges, faces=faces)


def test_module_export_and_return_contract() -> None:
    assert relative_module.__all__ == ["relative_chain_complex"]
    assert inspect.getdoc(relative_chain_complex)

    complex_ = _single_square_complex()
    vertices_before = complex_.vertices
    edges_before = complex_.edges
    faces_before = complex_.faces

    quotient = relative_chain_complex(
        complex_,
        vertex_ids=("v00", "v10"),
        edge_ids=("eh0",),
    )

    assert isinstance(quotient, ChainComplex2D)
    assert quotient.d1.dtype == np.uint8
    assert quotient.d2.dtype == np.uint8
    assert not quotient.d1.flags.writeable
    assert not quotient.d2.flags.writeable
    assert complex_.vertices == vertices_before
    assert complex_.edges == edges_before
    assert complex_.faces == faces_before


def test_single_square_relative_to_bottom_edge() -> None:
    complex_ = _single_square_complex()

    quotient = relative_chain_complex(
        complex_,
        vertex_ids=("v10", "v00"),  # reversed order must not change retained order
        edge_ids=("eh0",),
    )

    assert quotient.c0_labels == ("v01", "v11")
    assert quotient.c1_labels == ("eh1", "ev0", "ev1")
    assert quotient.c2_labels == ("f0",)
    expected_d1 = np.array(
        [
            [1, 1, 0],
            [1, 0, 1],
        ],
        dtype=np.uint8,
    )
    expected_d2 = np.array([[1], [1], [1]], dtype=np.uint8)
    assert np.array_equal(quotient.d1, expected_d1)
    assert np.array_equal(quotient.d2, expected_d2)
    assert not np.any(matmul(quotient.d1, quotient.d2))
    assert quotient.betti_1 == 0


def test_distance_two_planar_quotient_reproduces_reference_css_code() -> None:
    ambient = _distance_two_planar_ambient()

    quotient = relative_chain_complex(
        ambient,
        vertex_ids=["v[1,2]", "v[0,0]", "v[0,2]", "v[1,0]"],
        edge_ids=["e_h[0,2]", "e_h[0,0]"],
    )

    assert quotient.c0_labels == ("v[0,1]", "v[1,1]")
    assert quotient.c1_labels == (
        "e_h[0,1]",
        "e_v[0,0]",
        "e_v[1,0]",
        "e_v[0,1]",
        "e_v[1,1]",
    )
    assert quotient.c2_labels == ("f[0,0]", "f[0,1]")
    assert quotient.betti_1 == 1

    code = quotient.to_css_code()
    expected_hx = np.array(
        [
            [1, 1, 0, 1, 0],
            [1, 0, 1, 0, 1],
        ],
        dtype=np.uint8,
    )
    expected_hz = np.array(
        [
            [1, 1, 1, 0, 0],
            [1, 0, 0, 1, 1],
        ],
        dtype=np.uint8,
    )
    assert np.array_equal(code.hx, expected_hx)
    assert np.array_equal(code.hz, expected_hz)
    assert (code.n, code.k) == (5, 1)
    logicals = code.logical_basis()
    assert logicals.count == 1
    assert np.array_equal(matmul(logicals.x, logicals.z.T), np.eye(1, dtype=np.uint8))
    assert not np.any(matmul(code.hz, logicals.x.T))
    assert not np.any(matmul(code.hx, logicals.z.T))
    assert exact_distance(code) == CSSDistance(d_x=2, d_z=2, d=2)


def test_empty_subcomplex_matches_absolute_chain_complex() -> None:
    complex_ = _single_square_complex()
    absolute = complex_.to_chain_complex()
    quotient = relative_chain_complex(complex_)

    assert quotient.c0_labels == absolute.c0_labels
    assert quotient.c1_labels == absolute.c1_labels
    assert quotient.c2_labels == absolute.c2_labels
    assert np.array_equal(quotient.d1, absolute.d1)
    assert np.array_equal(quotient.d2, absolute.d2)


def test_full_subcomplex_produces_empty_retained_bases() -> None:
    complex_ = _single_square_complex()

    quotient = relative_chain_complex(
        complex_,
        vertex_ids=complex_.vertex_ids,
        edge_ids=complex_.edge_ids,
        face_ids=complex_.face_ids,
    )

    assert quotient.d1.shape == (0, 0)
    assert quotient.d2.shape == (0, 0)
    assert quotient.c0_labels == ()
    assert quotient.c1_labels == ()
    assert quotient.c2_labels == ()
    assert quotient.betti_1 == 0
    code = quotient.to_css_code()
    assert (code.n, code.k) == (0, 0)


def test_partial_empty_retained_bases_preserve_rectangular_shapes() -> None:
    complex_ = _single_square_complex()

    # Quotient out the entire 1-skeleton, leaving only the 2-cell.
    only_face = relative_chain_complex(
        complex_,
        vertex_ids=complex_.vertex_ids,
        edge_ids=complex_.edge_ids,
    )
    assert only_face.d1.shape == (0, 0)
    assert only_face.d2.shape == (0, 1)
    assert only_face.c0_labels == ()
    assert only_face.c1_labels == ()
    assert only_face.c2_labels == ("f0",)

    # Quotient out only all vertices, leaving edges and the face.
    no_vertices = relative_chain_complex(
        complex_,
        vertex_ids=complex_.vertex_ids,
    )
    assert no_vertices.d1.shape == (0, 4)
    assert no_vertices.d2.shape == (4, 1)
    assert no_vertices.c0_labels == ()
    assert no_vertices.c1_labels == complex_.edge_ids
    assert no_vertices.c2_labels == ("f0",)

    # Quotient out the square while keeping a dangling edge, leaving no faces.
    square_with_tail = CellComplex2D(
        vertices=complex_.vertices + (Vertex("v20", (2.0, 0.0)),),
        edges=complex_.edges + (Edge("tail", "v10", "v20"),),
        faces=complex_.faces,
    )
    no_faces = relative_chain_complex(
        square_with_tail,
        vertex_ids=complex_.vertex_ids,
        edge_ids=complex_.edge_ids,
        face_ids=complex_.face_ids,
    )
    assert no_faces.d1.shape == (1, 1)
    assert no_faces.d2.shape == (1, 0)
    assert no_faces.c0_labels == ("v20",)
    assert no_faces.c1_labels == ("tail",)
    assert no_faces.c2_labels == ()
    assert np.array_equal(no_faces.d1, np.array([[1]], dtype=np.uint8))


def test_face_with_empty_boundary_can_be_selected_without_edges() -> None:
    complex_ = CellComplex2D(
        vertices=(Vertex("v0"),),
        edges=(),
        faces=(Face("f0", ()), Face("f1", ())),
    )

    quotient = relative_chain_complex(complex_, face_ids=("f0",))

    assert quotient.c0_labels == ("v0",)
    assert quotient.c1_labels == ()
    assert quotient.c2_labels == ("f1",)
    assert quotient.d1.shape == (1, 0)
    assert quotient.d2.shape == (0, 1)


def test_cancelled_mod2_incidences_still_enforce_geometric_closure() -> None:
    # On the size-1 torus, d1 and d2 are identically zero over F_2 because
    # loop endpoints and opposite face-edge orientations cancel modulo two.
    torus_1 = square_toric_complex(1)
    d1, d2 = torus_1.boundary_matrices()
    assert not np.any(d1)
    assert not np.any(d2)

    with pytest.raises(ValueError, match="requires both endpoints"):
        relative_chain_complex(torus_1, edge_ids=("e_h[0,0]",))

    with pytest.raises(ValueError, match="requires boundary edge"):
        relative_chain_complex(torus_1, face_ids=("f[0,0]",))

    with pytest.raises(ValueError, match="requires boundary edge"):
        relative_chain_complex(
            torus_1,
            vertex_ids=("v[0,0]",),
            edge_ids=("e_h[0,0]",),
            face_ids=("f[0,0]",),
        )

    # Selecting the full closed subcomplex succeeds.
    closed = relative_chain_complex(
        torus_1,
        vertex_ids=("v[0,0]",),
        edge_ids=("e_h[0,0]",),
    )
    assert closed.c0_labels == ()
    assert closed.c1_labels == ("e_v[0,0]",)
    assert closed.c2_labels == ("f[0,0]",)
    assert closed.d1.shape == (0, 1)
    assert closed.d2.shape == (1, 1)


def test_edge_closure_checks_both_source_and_target() -> None:
    complex_ = _single_square_complex()

    with pytest.raises(ValueError, match="requires both endpoints"):
        relative_chain_complex(
            complex_,
            vertex_ids=("v00",),
            edge_ids=("eh0",),
        )

    with pytest.raises(ValueError, match="requires both endpoints"):
        relative_chain_complex(
            complex_,
            vertex_ids=("v10",),
            edge_ids=("eh0",),
        )


def test_face_closure_rejects_partial_boundary() -> None:
    complex_ = _single_square_complex()

    with pytest.raises(ValueError, match="requires boundary edge"):
        relative_chain_complex(
            complex_,
            vertex_ids=complex_.vertex_ids,
            edge_ids=("eh0", "eh1", "ev0"),
            face_ids=("f0",),
        )


def test_invalid_complex_and_bare_string_selections_raise_type_error() -> None:
    complex_ = _single_square_complex()

    with pytest.raises(TypeError, match="CellComplex2D"):
        relative_chain_complex(object())  # type: ignore[arg-type]

    with pytest.raises(TypeError, match="iterable of string ids"):
        relative_chain_complex(complex_, vertex_ids="v00")  # type: ignore[arg-type]

    with pytest.raises(TypeError, match="iterable of string ids"):
        relative_chain_complex(complex_, edge_ids=b"eh0")  # type: ignore[arg-type]

    with pytest.raises(TypeError, match="iterable of string ids"):
        relative_chain_complex(complex_, face_ids="f0")  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"vertex_ids": ("",)}, "non-empty strings"),
        ({"vertex_ids": (1,)}, "non-empty strings"),
        ({"vertex_ids": ("v00", "v00")}, "duplicate ids"),
        ({"vertex_ids": ("missing",)}, "Unknown vertex id 'missing'"),
        ({"edge_ids": ("",)}, "non-empty strings"),
        ({"edge_ids": ("eh0", "eh0")}, "duplicate ids"),
        ({"edge_ids": ("missing",)}, "Unknown edge id 'missing'"),
        ({"face_ids": ("",)}, "non-empty strings"),
        ({"face_ids": ("f0", "f0")}, "duplicate ids"),
        ({"face_ids": ("missing",)}, "Unknown face id 'missing'"),
    ],
)
def test_selection_label_validation(
    kwargs: dict[str, tuple[object, ...]],
    message: str,
) -> None:
    complex_ = _single_square_complex()

    with pytest.raises(ValueError, match=message):
        relative_chain_complex(complex_, **kwargs)  # type: ignore[arg-type]
