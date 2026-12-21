# Architecture

This document records the initial software boundaries for **homoloQode**. The
architecture is intentionally small enough for the toric-code MVP while keeping
later research directions separate from the stable mathematical core.

## Core pipeline

The first supported pipeline is

$$
\texttt{CellComplex2D}
\longrightarrow
\texttt{ChainComplex2D}
\longrightarrow
\texttt{CSSCode}.
$$

For a finite two-dimensional cell complex,

$$
C_2 \xrightarrow{\partial_2} C_1 \xrightarrow{\partial_1} C_0,
$$

the project uses column vectors and matrices with shapes

$$
\partial_1\in\mathbb F_2^{|C_0|\times|C_1|},
\qquad
\partial_2\in\mathbb F_2^{|C_1|\times|C_2|}.
$$

Physical qubits are the basis elements of $C_1$, and

$$
H_X=\partial_1,
\qquad
H_Z=\partial_2^T.
$$

Consequently,

$$
H_XH_Z^T=\partial_1\partial_2=0.
$$

The core and experiment layers have distinct responsibilities:

* `homoloqode.topology` stores cells, attaching data, boundary maps, and
  reference cellulations.
* `homoloqode.algebra` implements exact binary linear algebra. NumPy's
  real-valued rank and solver functions are not used for these calculations.
* `homoloqode.codes` stores abstract CSS codes and derives syndromes,
  stabilizers, paired logical operators, and exact small-code distances.
* `homoloqode.decoders` consumes code objects and explicit syndromes. Its
  exhaustive decoder is a deterministic small-code reference implementation,
  with explicit guards around exponential searches.
* `homoloqode.noise` samples reproducible binary Pauli errors from an explicit
  NumPy random generator.
* `homoloqode.experiments` coordinates noise, algebraic syndrome calculation,
  decoding, and residual classification without owning any of those
  algorithms.
* `homoloqode.visualization` renders the square toric complex and optional
  error, syndrome, and logical overlays without mutating mathematical objects.

Qiskit objects do not appear in these layers.

## Ordering and X/Z conventions

Public binary arrays use stable explicit orders; callers must not infer order
from sets or reconstructed identifiers.

| Object | Axis/order convention |
|---|---|
| `CellComplex2D` | Vertex, edge, and face tuple order defines the bases of $C_0$, $C_1$, and $C_2$ |
| `ChainComplex2D.d1` | Rows are `c0_labels`; columns are `c1_labels` |
| `ChainComplex2D.d2` | Rows are `c1_labels`; columns are `c2_labels` |
| `CSSCode.hx` | Rows are `x_check_labels`; columns are `qubit_labels` |
| `CSSCode.hz` | Rows are `z_check_labels`; columns are `qubit_labels` |
| `PauliError` and corrections | Vector position follows `qubit_labels` |
| `CSSSyndrome.x_checks` | Position follows `x_check_labels`; detects Z-error support through $H_Xe_Z$ |
| `CSSSyndrome.z_checks` | Position follows `z_check_labels`; detects X-error support through $H_Ze_X$ |
| `LogicalBasis.x` and `.z` | Columns follow `qubit_labels`; paired logical operators share a row index |
| Qiskit syndrome results | Displayed bitstrings are reversed into check-row order before constructing `CSSSyndrome` |

The top-level package exports the topology/code construction API and the
square-toric plotting convenience function. Decoder, noise, experiment, and
Qiskit APIs are exported from their named subpackages so their layer ownership
remains visible at import sites.

## Cell representation

Cells have stable string identifiers and an explicit tuple order. An edge is
identified independently of its endpoints, so loops and parallel edges are
valid. A face boundary is an ordered closed walk of oriented edge references.
Orientations are retained even though signs disappear after reduction over
$\mathbb F_2$.

Boundary matrices are derived by accumulating incidences modulo two. They are
not constructed from sets: repeated incidences must cancel, particularly in
small periodic cellulations.

The v0.2.0 planar family uses a relative complex with the top and bottom
rough sides selected as a subcomplex. Its geometry, retained bases, check
ordering, and logical-distance derivation are specified in
[Planar surface-code conventions](planar_conventions.md).

## Package layout

```text
src/homoloqode/
├── algebra/          exact linear algebra over F_2
├── topology/         cells, chain complexes, and cellulation factories
├── codes/            CSS code objects and logical operators
├── decoders/         deterministic reference decoders for small codes
├── noise/            reproducible physical Pauli noise models
├── experiments/      reusable trial and aggregate experiment APIs
├── visualization/    Matplotlib views of the periodic square lattice
├── cohomology/       future cup products and cohomology operations
├── khovanov/         future graded/Khovanov chain-complex adapters
├── transformations/ future homology-preserving transformations
└── integrations/     required Qiskit layer and future external adapters
```

## Memory-experiment boundary

The MVP experiment pipeline is

```text
CSSCode + IndependentPauliNoise + CSSDecoder
    -> sampled PauliError
    -> CSSSyndrome
    -> CSSDecodeResult
    -> ResidualClass
    -> MemoryTrialResult / MemoryExperimentResult
```

A decoder crosses this boundary as a typed callable from a `CSSCode` and
`CSSSyndrome` to a `CSSDecodeResult`. The default is the exhaustive small-code
decoder, while configured or future decoders can be supplied without changing
the experiment loop.

The experiment layer creates one seeded `numpy.random.Generator` per repeated
experiment and reuses it for every trial. Aggregate results retain only
mutually exclusive counts. Decoder exceptions, including bounded-search
failures, propagate to the caller rather than being counted as logical
failures. Plotting remains in `homoloqode.visualization`, while parameter
sweeps, tables, plots of aggregate results, and interpretation remain in
notebooks.

## Extension boundaries

### Cup products and logical gates

A cup product requires more information than arbitrary boundary or check
matrices. Future implementations belong in `homoloqode.cohomology` and should
declare the extra structure they require, such as an ordered simplicial or
cubical complex, a cellular diagonal approximation, or a preorientation.

The intended future pipeline is

$$
\text{structured cochain complex}
\longrightarrow
\text{integrated cohomology operation}
\longrightarrow
\text{logical action}
\longrightarrow
\text{Qiskit physical circuit}.
$$

Logical-gate circuits belong in an integration layer and must distinguish
code-space preservation, constant depth, and fault tolerance as separate
claims.

The `v0.5.0` reference case is a Clifford CZ operation between two copies of
a 2D toric code, using the existing three-term model plus the required product
data. The three-copy 3D toric CCZ example needs additional complex data and
products extending into degree three. It is deferred until that representation
and its implementation scope are agreed; the general graded abstraction is
planned for `v0.6.0`.

The required comparison is a two-copy cup-product CZ on a fixed ordered
triangulation of $\mathbb{RP}^2$ over $\mathbb F_2$. It uses the same three-term
model with explicit simplicial product data and a mod-two fundamental cycle.
Its nonzero degree-one cup square provides a contrast with the torus. The
fixture does not imply general support for nonorientable-surface generation;
its construction and validation criteria are defined in the
[roadmap](roadmap.md#comparison-example).

### Khovanov-related codes

Khovanov complexes are graded and are not naturally restricted to three chain
groups. A future `GradedChainComplex` should therefore live in
`homoloqode.khovanov`, with an explicit adapter that selects a three-term window
or otherwise constructs a CSS code. The MVP's `ChainComplex2D` should not be
stretched into a premature general-purpose Khovanov representation.

### Homology-preserving transformations

Transformations belong in `homoloqode.transformations`. A transformation should
return a new complex together with enough data to verify the claimed relation,
such as chain maps, a chain homotopy, or a sequence of elementary
expansion/collapse certificates.

Experiments should compare at least:

* homology dimensions;
* physical qubit count $n$;
* check counts, ranks, and weights;
* logical-qubit count $k$;
* distance, when an exact or bounded computation is available.

Preserving homology alone does not imply preservation of the physical CSS code.

## Implemented MVP milestones

1. Construct and validate a periodic square cellulation.
2. Produce $\partial_1$, $\partial_2$, $H_X$, and $H_Z$.
3. Verify toric-code check ranks and $[[n,k]]$ parameters for sizes two and
   three.
4. Compute syndromes and paired logical representatives over $\mathbb F_2$.
5. Add Qiskit export and ideal syndrome-extraction circuits.
6. Compute exact small-code distances and decode syndromes exhaustively.
7. Run reproducible memory experiments and visualize periodic-lattice data.
