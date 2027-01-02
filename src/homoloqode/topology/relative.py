"""Build relative binary chain complexes from subcomplex labels."""

from __future__ import annotations

from collections.abc import Iterable

import numpy as np

from homoloqode.topology.cell_complex import CellComplex2D
from homoloqode.topology.chain_complex import ChainComplex2D


def _normalize_selection(
    ids: Iterable[str],
    *,
    known_ids: frozenset[str],
    kind: str,
) -> frozenset[str]:
    if isinstance(ids, (str, bytes)):
        raise TypeError(
            f"{kind} selection must be an iterable of string ids, "
            f"not {type(ids).__name__}."
        )
    selected = tuple(ids)
    for label in selected:
        if not isinstance(label, str) or not label:
            raise ValueError(f"{kind} ids must be non-empty strings.")
    unique = frozenset(selected)
    if len(unique) != len(selected):
        raise ValueError(f"{kind} selection contains duplicate ids.")
    unknown = [label for label in selected if label not in known_ids]
    if unknown:
        raise ValueError(
            f"Unknown {kind.lower()} id {unknown[0]!r} in subcomplex selection."
        )
    return unique


def _validate_subcomplex_closure(
    complex_: CellComplex2D,
    *,
    vertex_ids: frozenset[str],
    edge_ids: frozenset[str],
    face_ids: frozenset[str],
) -> None:
    for face in complex_.faces:
        if face.id not in face_ids:
            continue
        for reference in face.boundary:
            if reference.edge_id not in edge_ids:
                raise ValueError(
                    f"Selected face {face.id!r} requires boundary edge "
                    f"{reference.edge_id!r} to be selected in the subcomplex."
                )

    for edge in complex_.edges:
        if edge.id not in edge_ids:
            continue
        if edge.source not in vertex_ids or edge.target not in vertex_ids:
            raise ValueError(
                f"Selected edge {edge.id!r} requires both endpoints "
                f"{edge.source!r} and {edge.target!r} to be selected in the "
                "subcomplex."
            )


def relative_chain_complex(
    complex_: CellComplex2D,
    *,
    vertex_ids: Iterable[str] = (),
    edge_ids: Iterable[str] = (),
    face_ids: Iterable[str] = (),
) -> ChainComplex2D:
    """Build the relative chain complex ``C_*(K, A) = C_*(K) / C_*(A)`` over :math:`\\mathbb F_2`.

    Import from ``homoloqode.topology.relative``.

    ``vertex_ids``, ``edge_ids``, and ``face_ids`` name the cells in the
    subcomplex ``A``. Before forming the quotient, this function checks that
    ``A`` is closed using the cell data of ``complex_``: every selected edge
    needs both endpoints in ``vertex_ids``, and every selected face needs all
    edges of its boundary in ``edge_ids``, even when incidences cancel mod 2.

    The relative boundary maps keep the unselected rows and columns of ``d1``
    and ``d2`` in the original order of ``complex_``, no matter how the input
    labels are ordered. The returned ``ChainComplex2D`` stores validated,
    read-only binary copies, works with ``to_css_code()``, and leaves
    ``complex_`` unchanged.

    Args:
        complex_: Ambient 2D cell complex ``K``.
        vertex_ids: Vertex labels in the subcomplex ``A``.
        edge_ids: Edge labels in the subcomplex ``A``.
        face_ids: Face labels in the subcomplex ``A``.

    Returns:
        A ``ChainComplex2D`` for ``K / A`` with retained labels in the order
        of ``complex_``.

    Raises:
        TypeError: If ``complex_`` is not a ``CellComplex2D``, or if any
            selection is a single ``str`` or ``bytes``.
        ValueError: If any label is invalid, repeated, unknown in
            ``complex_``, or leaves the subcomplex ``A`` unclosed.
    """

    if not isinstance(complex_, CellComplex2D):
        raise TypeError("complex_ must be a CellComplex2D.")

    selected_vertices = _normalize_selection(
        vertex_ids,
        known_ids=frozenset(complex_.vertex_ids),
        kind="Vertex",
    )
    selected_edges = _normalize_selection(
        edge_ids,
        known_ids=frozenset(complex_.edge_ids),
        kind="Edge",
    )
    selected_faces = _normalize_selection(
        face_ids,
        known_ids=frozenset(complex_.face_ids),
        kind="Face",
    )
    _validate_subcomplex_closure(
        complex_,
        vertex_ids=selected_vertices,
        edge_ids=selected_edges,
        face_ids=selected_faces,
    )

    retained_vertices = [
        index
        for index, label in enumerate(complex_.vertex_ids)
        if label not in selected_vertices
    ]
    retained_edges = [
        index
        for index, label in enumerate(complex_.edge_ids)
        if label not in selected_edges
    ]
    retained_faces = [
        index
        for index, label in enumerate(complex_.face_ids)
        if label not in selected_faces
    ]

    d1, d2 = complex_.boundary_matrices()
    d1_rel = d1[np.ix_(retained_vertices, retained_edges)]
    d2_rel = d2[np.ix_(retained_edges, retained_faces)]

    return ChainComplex2D(
        d1=d1_rel,
        d2=d2_rel,
        c0_labels=tuple(complex_.vertex_ids[index] for index in retained_vertices),
        c1_labels=tuple(complex_.edge_ids[index] for index in retained_edges),
        c2_labels=tuple(complex_.face_ids[index] for index in retained_faces),
    )


__all__ = ["relative_chain_complex"]
