# homoloQode roadmap

## Where we are

Release `v0.1.0` provides a tested reference implementation for small
homological CSS codes. The next versions build on that foundation and move the
project toward broader code families and original research questions.

The planned development and release order reflects our priorities and a
progression toward broader research questions:

$$
\text{boundaries and relative homology}
\longrightarrow
\text{scalable experiments}
\longrightarrow
\text{complex transformations}
\longrightarrow
\text{cohomological gates}
\longrightarrow
\text{graded and Khovanov complexes}
$$

This sequence determines which milestone we work on next. Mathematical and
software dependencies are recorded in individual issues, while the project
follows the sequential development policy below.

The version numbers describe goals, not fixed deadlines. A version can be
split if the mathematics or implementation turns out to need more work than
expected.

## Milestones and sequential development

Each version is a release milestone containing several bounded issues, with
mathematical work, implementation, validation, documentation, and review. The
completed `v0.1.0` MVP followed this pattern with ten issues. Later milestones
follow the same planning model, although their size and research uncertainty
can differ.

Development proceeds one milestone at a time to keep priorities, review,
integration, and release contents clear. Complete, validate, and release
`v0.2.0` before starting work on `v0.3.0`, and do the same before starting
`v0.4.0`. This policy also applies to the later milestones.

Research, prototypes, implementation, and individual issues for a later
milestone wait until the preceding milestone is released. Some tasks may be
technically independent of earlier features; that independence does not change
the agreed development order. Future directions remain documented here without
becoming concurrent work streams.

Each milestone has its own issue plan, acceptance criteria, documentation,
integration review, and release audit. Agree on ownership and review
responsibilities when creating its issues. A version groups several issues;
it does not automatically assign the whole milestone to one collaborator.

If a different priority or grouping would better serve the project, discuss
and update the roadmap's scope, order, and numbering before starting the
affected work. A change in direction should be an explicit planning decision.

Patch releases correct an already released version without adding features
from a later milestone. If `main` has advanced, prepare the patch from the
affected release's tag on a maintenance branch and apply the fix to ongoing
development where relevant. For example, `v0.2.1` is a fix to `v0.2.0`, not
a delivery of planned `v0.3.0` features.

## What every version should include

- Clear mathematical definitions and conventions
- Stable ordering for bases, qubits, checks, syndromes, and logical operators
- A clean separation between topology, algebra, codes, decoders, experiments,
  and external integrations
- Small examples whose answers can be checked independently
- References for mathematical constructions and a clear distinction between
  reproduced results and new observations
- Tests for mathematical identities as well as software behavior
- Clear complexity limits and a distinction between exact and heuristic results
- Seeded randomness and enough metadata to reproduce experiments
- An executable notebook for the main workflow
- Updated API documentation, glossary, architecture notes, and changelog
- Documented migrations when a public API or convention changes
- A complete test and notebook run in CI
- Carefully stated claims about scalability, thresholds, locality, and fault
  tolerance

Mathematical research, software design, implementation, documentation, and
review are shared parts of the project. Work ownership can be decided when the
issues for each version are created.

---

## v0.2.0 - Surface codes and relative homology

### Goal

Extend the current periodic toric-code model to planar surface codes with
physical boundaries. A user should be able to see how boundary types and
relative homology determine checks, logical strings, and distance.

This version also includes a bounded educational belief-propagation (BP)
example on the existing toric code, as specified below. Surface codes and
relative homology remain the main goal; the broader scalable-decoding and
noisy-syndrome work remains in `v0.3.0`.

### v0.2.0 work packages

The following issues cover the milestone. GitHub issues contain the detailed
requirements and acceptance criteria. The numbers follow dependency order,
and independent issues can proceed in parallel.

| Issue | Objective | Work state | Primary | Blocking dependencies |
|---|---|---|---|---|
| [V02-01] | Relative homology and planar conventions | Open | Claudia | None |
| [V02-02] | Construct relative chain complexes | Open | Claudia | None |
| [V02-03] | Explain and implement binary BP in a toric notebook | Open | Amey | None |
| [V02-04] | Build the planar cellulation and label boundaries | Open | Amey | V02-01 |
| [V02-05] | Independent planar reference examples | Open | Amey | V02-01 |
| [V02-06] | Public planar construction API | Open | Claudia | V02-02, V02-04 |
| [V02-07] | Evaluate BP corrections and compare to exhaustive decoding | Open | Claudia | V02-03 |
| [V02-08] | Validate the planar API against independent references | Open | Amey | V02-05, V02-06 |
| [V02-09] | Visualize the planar patch and its overlays | Open | Claudia | V02-06 |
| [V02-10] | Derive and exercise a planar code in a notebook | Open | Amey | V02-08, V02-09 |
| [V02-11] | Write the short technical note | Open | Amey | V02-07, V02-10 |
| [V02-12] | Integrate, document, validate, and release v0.2.0 | Open | Claudia | V02-01 through V02-11 |

### Blocking relationships

Dependencies accumulate along each incoming path. A junction requires both
branches to be complete.

```text
V02-01 Conventions ──┬──> V02-04 Geometry ────┐
                     │                        │
                     │    V02-02 Quotient ────┴──> V02-06 API ──┬──> V02-09 Plot ───┐
                     │                                          │                   │
                     └──> V02-05 References ────────────────────┴──> V02-08 Tests ──┴──> V02-10 Notebook ──┐
                                                                                                           │
V02-03 BP notebook ──> V02-07 BP evaluation ───────────────────────────────────────────────────────────────┴──> V02-11 Note ──> V02-12 Release
```

- V02-01, V02-02 and V02-03 can start independently.
- Amey can work on V02-03 while Claudia writes V02-01. Once V02-01 is
  complete, Amey can complete V02-04 and V02-05 using the existing package.
- V02-06 combines the relative quotient from V02-02 with the geometry from
  V02-04. V02-08 and V02-09 can then proceed in parallel.
- V02-12 completes the milestone after all preceding work packages.

### Mathematical work

This version needs a consistent convention for:

- A cell complex with distinguished boundary subcomplexes
- Rough and smooth boundary components
- Relative chain groups

  $$
  C_p(K,A)=C_p(K)/C_p(A)
  $$

- Relative boundary maps satisfying

  $$
  \partial_{p-1}^{\mathrm{rel}}\partial_p^{\mathrm{rel}}=0
  $$

- Primal and dual relative cycles representing logical operators
- The cells that carry physical qubits
- The checks retained or removed at each type of boundary
- The pairing between logical X and Z representatives
- The relation between code distance and the shortest nontrivial relative and
  dual cycles

These conventions should be written down before they are encoded in a
surface-code generator. If the literature uses competing boundary names or
labeling conventions, the chosen convention should be stated explicitly.
The coordinate realization and its mathematical derivations are documented
in [Planar surface-code conventions](planar_conventions.md).

### Expected software

- Boundary metadata that works with the existing cell-complex model
- Exact relative-homology operations over $\mathbb F_2$
- At least one public family of planar surface codes
- Stable labels for data qubits, checks, and boundary components
- Construction of $H_X$ and $H_Z$ from the relative-chain model
- Logical-basis and exact-distance support for small planar examples
- Reuse of the existing noise, exhaustive decoder, residual classifier, and
  memory-experiment APIs
- Visualization of rough and smooth boundaries, errors, syndromes, and
  logical strings
- A notebook that derives and exercises a planar code from beginning to end
- A short technical note that presents the `v0.1.0` foundation and explains
  the extension to planar boundaries and relative homology

The toric-code API and examples should continue to work unless a documented
API improvement makes a change necessary.

### Understanding syndrome decoding with belief propagation on a small toric code

The goal is to understand syndrome decoding through a small, transparent BP
implementation and an executable notebook. Use the existing square toric-code
construction, independent X errors with a stated per-qubit probability, and
perfect syndrome measurements. No surface-code generator is needed for this
example, so it can be developed within `v0.2.0` before the planar construction
is finished.

The four required deliverables are:

1. **An explained end-to-end notebook.** Construct a small toric code, show
   fixed X-error supports and seeded samples, and compute
   $s_Z=H_Ze_X$ over $\mathbb F_2$. Draw the Tanner graph of $H_Z$, identifying
   qubit nodes, check nodes, and their incidence edges. Explain how the error
   probability supplies the prior beliefs and how the syndrome constrains
   the messages. Keep the physical lattice and the Tanner graph conceptually
   distinct, with explicit qubit and check ordering.
2. **A small, inspectable binary BP implementation.** Choose and document one
   message-update rule and one update schedule. Explain initialization,
   check-to-qubit and qubit-to-check messages, posterior beliefs, and hard
   decisions. Set an explicit iteration limit, handle numerical edge cases,
   and retain enough iteration history to inspect the messages. Return the
   proposed X correction, the iteration count, and whether it satisfies
   $H_Z\widehat e_X=s_Z$. The decoder receives only the check matrix,
   syndrome, noise probabilities, and algorithm settings; it must not use
   the actual error supplied by the experiment.
3. **Correction and residual interpretation.** Check syndrome consistency
   explicitly, then use the existing residual classifier on
   $e_X+\widehat e_X$ with zero Z support. Explain stabilizer success,
   logical failure, and a residual with nonzero syndrome. Discuss the role of
   short cycles and degeneracy, and include a reproducible case in which BP
   does not satisfy the syndrome within the iteration limit. Report that
   outcome explicitly rather than silently replacing it with an exhaustive
   correction. Satisfying the syndrome does not establish logical success or
   minimum correction weight.
4. **A small reproducible comparison with the exhaustive decoder.** Reuse
   the existing decoder as a reference on the same tractable toric code,
   fixed errors, and seeded samples. Report syndrome satisfaction, logical
   outcomes, and iterations or runtime with the relevant settings recorded.
   Do not require identical corrections or equal performance: different
   corrections may be valid, and BP is not guaranteed to find a minimum-weight
   correction. Include noiseless and simple single-error cases and tests of
   the selected message rule and syndrome checks.

The implementation may initially be a notebook-local helper or a small
educational module. A general public decoder API or integration into the
memory-experiment engine is not required. The notebook and any supporting
tests must run in the normal project checks, with explicit limits on example
size, iteration history, and runtime.

This example does not include Z/Y-noise decoding, BP+OSD post-processing,
external decoder adapters, large-code benchmarks, repeated syndrome rounds,
measurement noise, or circuit-level noise. It makes no scalability or
threshold claim. General decoder integration and scalable evaluation remain
in `v0.3.0`; including this educational example in `v0.2.0` does not start
those later work packages.

### Validation

- A documented planar family encoding one logical qubit
- Two or more small sizes with independently known $[[n,k,d]]$ parameters
- Verification of the relative boundary-of-boundary identity
- Verification of CSS commutation
- Logical X and Z representatives with the expected pairing
- Errors that terminate at an allowed boundary and produce the expected
  syndrome
- Errors that cannot terminate at the opposite boundary
- Exact distance matching the geometry for sizes within the search limit
- Deterministic decoding and residual-classification examples
- Regression tests confirming that toric-code conventions have not changed

### Complete when

A new user can construct a planar surface code, trace its checks and logicals
back to relative homology, run the existing error-correction workflow, and
reproduce the reference parameters and visualization from a clean install.
The educational toric BP notebook and its four deliverables must also be
reproducible, with syndrome consistency and logical success assessed
separately and non-convergence demonstrated explicitly.

### Not included yet

- Repeated noisy syndrome rounds
- Circuit-level noise
- Scalable decoding beyond the bounded educational toric BP example
- Threshold estimates
- Lattice surgery, code deformation, twists, or punctures
- Fault-tolerant logical-gate claims

---

## v0.3.0 - Scalable decoding and noisy syndrome experiments

### Goal

Move beyond exhaustive small-code demonstrations. This version adds optional
adapters for scalable decoding and stabilizer-circuit simulation while keeping
the algebraic core independent of those tools.

### Planning boundary

The educational toric BP example in `v0.2.0` provides a learning reference,
not the scalable decoder integration required here. This milestone should
reuse its conventions and lessons while evaluating suitable decoder methods;
it does not require promoting that teaching implementation into a production
decoder.

This milestone contains two substantial work packages:

1. Scalable decoding of algebraic syndromes, seeded batch experiments,
   uncertainty intervals, and benchmarks against the exact reference path
2. Repeated syndrome-extraction circuits, measurement and circuit-level noise,
   detector histories, and decoding of noisy memory experiments

Plan and develop these packages after `v0.2.0` has been released. The second
builds on agreed decoder, noise, and ordering conventions. When creating
issues, decide whether these packages should become separate sequential
releases and update the later version numbers together if needed. Until that
decision, both remain part of the `v0.3.0` completion criteria below.

### Mathematical and experimental work

- Separate phenomenological and circuit-level noise models
- Represent data errors, measurement errors, detectors, and logical
  observables explicitly
- Convert repeated noisy syndrome rounds into detector events
- Define an explicit repeated syndrome-extraction schedule for at least one
  supported code family
- Relate circuit measurements, detector events, and logical observables to the
  algebraic conventions
- Define spatial and temporal boundary conventions
- Define decoder input and output ordering
- Classify residual logical failures after repeated rounds
- Report logical failure rates with trial counts and uncertainty intervals
- Distinguish a finite-size crossing experiment from a defensible threshold
  estimate

### Expected software

- A decoder protocol that supports syndrome histories
- A PyMatching adapter or an equivalent documented scalable decoder
- A Stim adapter for supported memory circuits and detector models
- Repeated syndrome-extraction circuits for at least one supported code family
- Optional dependency groups that keep the mathematical core lightweight
- Seeded batch experiments with machine-readable result records
- Confidence intervals and explicit trial counts
- Parameter sweeps across code sizes and physical error rates
- A notebook comparing the exact small-code path with the scalable path
- Basic runtime and memory benchmarks with the hardware context recorded

### Validation

- Agreement between scalable and exhaustive decoding on small shared cases
- Noiseless experiments and simple single-error cases
- Agreement between noiseless circuit measurements and algebraic syndromes in
  every round
- Tests for detector ordering and round boundaries
- Deterministic output for fixed seeds
- Aggregate experiments whose retained memory does not grow with the number of
  trials unless samples are explicitly requested
- Examples larger than the exhaustive-decoder guard allows
- Careful interpretation of finite-size results without unsupported threshold
  claims

### Complete when

The same documented code family can be run through both the exact workflow and
an optional scalable workflow with consistent conventions and reproducible
logical-failure statistics.

### Not included yet

- Quantum-hardware execution
- A universal circuit compiler
- Production-scale distributed simulation
- A hardware-validated noise model
- Threshold claims without enough sizes and statistics

---

## v0.4.0 - Homology-preserving transformations

### Goal

Study transformations that preserve homology while changing the chain complex
and possibly the physical CSS code. This is the first version centered on an
original comparative research question rather than only adding another code
family.

### Mathematical work

Start with a restricted set of transformations such as:

- Elementary expansions and collapses
- Addition or removal of cancellable generator pairs
- Controlled subdivision or refinement
- Addition of redundant cells or checks
- Explicit chain maps between original and transformed complexes
- Chain-homotopy certificates when available

For every transformation, distinguish:

- Preservation of the chain condition
- Preservation of homology dimensions
- Preservation of identified homology classes
- Equivalence or nonequivalence of the resulting physical CSS codes
- Changes to geometry, locality, and check weights
- Changes to logical-operator support and any available logical-gate
  construction

Preserving homology alone does not prove that distance, decoder behavior, or
fault-tolerance properties are preserved.

### Expected software

- A result object containing the transformed complex and its provenance
- Explicit maps or certificates that can be checked automatically
- Validation that transformed boundary maps still compose to zero
- Comparisons of $n$, $k$, check counts, ranks, check weights, qubit
  participation, $d_X$, $d_Z$, and overall distance where computable
- Transport or comparison of selected homology and logical representatives
- Comparison of logical support geometry and known gate constructions when
  relevant
- Geometry-aware before-and-after visualization
- Decoder and memory-experiment comparisons for tractable examples
- A notebook presenting at least one nontrivial transformation

### Validation

At least one reversible or independently checkable transformation should:

- Preserve the relevant homology
- Change at least one physical-code property
- Provide a machine-checkable map or certificate
- Work on more than one input size
- Reject an invalid transformation in a negative test
- Record whether distance is preserved, improved, reduced, or unknown because
  of computational limits

### Complete when

homoloQode can apply a documented transformation, verify its homological
claim, and produce a reproducible comparison showing how the associated CSS
realization changed.

### Not included yet

- Arbitrary topology simplification
- An optimizer guaranteed to improve code distance
- A classification of every homology-preserving transformation
- Automatic claims of local-unitary or fault-tolerant equivalence

---

## v0.5.0 - Cohomology operations and logical gates

### Goal

Add the cochain-level structure needed to construct and verify logical
operations from cup products and related cohomology operations. The main task
is to connect a mathematical invariant to its logical action and then to a
concrete physical circuit for a restricted example.

The required reference construction is the Clifford CZ operation between two
copies of a two-dimensional toric code. This milestone uses the existing
three-term chain model together with explicitly supplied product structure.
The three-copy toric CCZ example from
[*Cups and Gates I*](https://arxiv.org/abs/2410.16250) requires a
three-dimensional complex and products extending into degree three; that
additional representation is outside this milestone. The general graded
abstraction is planned for `v0.6.0`, whose release scope remains focused on
Khovanov-related codes. A toric CCZ implementation needs its own agreed scope
once the required representation is available.

### Comparison example

The required comparison is the two-copy cup-product CZ construction
for a homological CSS code on a fixed finite ordered triangulation of the real
projective plane $\mathbb{RP}^2$, over $\mathbb F_2$. The triangulation, vertex
ordering, edge-qubit labels, and degree-two fundamental cycle must be supplied
explicitly. This is a bounded reference example using the three-term model
and the ordinary simplicial cup product; it does not require a general
nonorientable-surface generator.

The mathematical contrast with the torus is independently known. For
$\mathbb{RP}^2$,

$$
H^*(\mathbb{RP}^2;\mathbb F_2)=\mathbb F_2[a]/(a^3),
\qquad |a|=1,
\qquad \langle a\cup a,[\mathbb{RP}^2]\rangle=1.
$$

Each copy therefore encodes one logical qubit. The expected two-copy phase
on logical bits $x,y\in\mathbb F_2$ is $(-1)^{xy}$, giving a logical CZ.
For the torus, every degree-one class has zero cup square, and the nonzero
pairings are between distinct basis classes. The comparison tests these
different cohomology pairings and the resulting logical CZ couplings. It uses
the same ordinary cup operation on a different topology.

The projective plane is nonorientable, so integration here means evaluation
on its mod-two fundamental cycle; no integral orientation is assumed. See
[Hatcher, Section 3.2, Examples 3.7 and 3.8](https://pi.math.cornell.edu/~hatcher/AT/ATch3.pdf)
for the surface cup products and
[*Cups and Gates I*, Sections 2.3 and 4.1](https://arxiv.org/html/2410.16250v2)
for the simplicial product and the passage from cohomology invariants to
logical phases. The circuit and its logical action must be derived
and verified in the project. Code distance and performance improvements are
outside this comparison's acceptance criteria.

### Mathematical work

- Ordered cochain complexes

  $$
  C^0\xrightarrow{\delta^0}C^1\xrightarrow{\delta^1}C^2
  $$

- The dual relationship between boundary and coboundary maps
- The extra combinatorial data required by the chosen product, such as an
  ordering, cellular diagonal approximation, or preorientation
- A cup product for an explicit class of simplicial or cubical complexes
- The cochain-level Leibniz rule and any integrated form used
- Evaluation or integration of top-degree cochains
- Conditions that make an integrated product depend only on cohomology classes
- The resulting phase function on encoded basis states
- The expected Clifford-hierarchy level of each construction

Possible extensions include preorientations, higher cup products, Steenrod
squares, Bockstein homomorphisms, and operations from recent papers. Each
operation needs its own domain and hypotheses. It should not be treated as
interchangeable with the ordinary cup product.

A cup product must not be inferred from boundary matrices or CSS check
matrices alone. Its required combinatorial structure should be part of the
input and preserved explicitly.

### Expected software

- A cochain representation compatible with existing ordered chain data
- A validated cup product for at least one supported class of complexes
- Tests that integrated products are invariant under changes of cohomology
  representatives
- A two-copy toric-code CZ construction as the main reference example
- A Qiskit circuit or circuit description for the corresponding physical
  operation
- Independent verification of the logical action
- A structured way to register and compare other cohomology operations
- A two-copy $\mathbb{RP}^2$ cup-product CZ comparison using the specified
  ordered triangulation and its mod-two fundamental cycle
- A notebook deriving the mathematics and checking the circuit action

### Validation

- Verify the chosen product's cochain identities, including the required
  Leibniz rule or integrated form
- Verify that integrated products are unchanged when cocycle representatives
  are shifted by coboundaries in either code copy
- Compute the bilinear phase on an explicitly ordered logical basis and check
  that it gives the intended logical CZ couplings
- Verify independently that the physical circuit preserves the joint code
  space and implements that logical action, for example by conjugating
  stabilizers and logical Pauli operators
- Repeat the reference checks for at least two small toric-code sizes
- Reject product data that violate the required identities or invariance
  conditions
- For the $\mathbb{RP}^2$ example, verify the chain condition, CSS
  commutation, $k=1$ per copy, and the nonzero integrated cup square
- Verify representative invariance, joint code-space preservation, and the
  logical CZ action for the $\mathbb{RP}^2$ circuit independently of the
  cohomology calculation
- Record circuit depth, connectivity, and error propagation separately from
  any fault-tolerance claim

### Claims that must remain separate

- Preservation of the code space
- Implementation of the intended logical unitary
- Constant circuit depth
- Geometric locality
- Bounded error propagation
- Fault tolerance under a stated noise and correction model

Proving one of these does not automatically prove the others.

### Complete when

The two-copy toric CZ construction has been derived, implemented, and verified
from its cochain definition through its logical action and physical circuit.
The two-copy $\mathbb{RP}^2$ comparison has also been derived and
validated against its known cup pairing and expected logical CZ action, with
assumptions and limitations stated clearly for both constructions.

### Not included yet

- A universal fault-tolerant gate set
- The three-copy 3D toric CCZ construction or a general non-Clifford gate
  framework
- Arbitrary cup products on every `CellComplex2D`
- Unsupported fault-tolerance claims
- Every operation identified in the literature
- Khovanov-specific operations

---

## v0.6.0 - Graded complexes and Khovanov-related codes

### Goal

Generalize the algebraic layer beyond three-term, ungraded cell complexes and
use the new representation to reproduce and study small quantum codes derived
from Khovanov-type chain complexes.

This work belongs in `v0.6.0` because it depends on ideas developed in earlier
versions: explicit ordering, code adapters, comparison tools, logical-map
analysis, and a clear separation between a chain complex and its associated
physical code.

### Mathematical work

- Finite chain complexes with an arbitrary consecutive degree range
- Graded or bigraded basis elements
- Degree-indexed differentials whose consecutive compositions vanish
- Homology computed degree by degree
- An exact relationship between a selected complex window and a CSS code
- Grading shifts and sign conventions for the chosen Khovanov construction
- A clear account of what is lost over $\mathbb F_2$ when signs or torsion
  matter

`ChainComplex2D` should remain focused on the original pipeline. A separate
graded-complex abstraction should represent the more general mathematics.

### Expected software

- An ordered `GradedChainComplex` or equivalent public abstraction
- Degree-aware and grading-aware basis labels and differentials
- Validation and homology computations across all represented degrees
- An explicit adapter from a documented three-term window or published
  construction to `CSSCode`
- A small and reproducible Khovanov-related reference example
- Comparisons of $n$, $k$, checks, ranks, logical representatives, and exact
  distance when feasible
- Provenance connecting generated matrices to the original graded basis
- An investigation of natural maps or operations that may induce logical maps
- A notebook connecting the source construction to the resulting quantum code

### Validation

The main example should:

- Reproduce published or independently checkable chain and code data
- Verify every consecutive differential composition
- Preserve grading metadata through the code adapter
- State what information is discarded when selecting a CSS window
- Distinguish properties of the full Khovanov complex from properties of the
  resulting CSS code
- Remain small enough to check ranks, homology, logicals, and distance
  independently

### Complete when

homoloQode can represent a documented graded complex, verify its algebra,
derive a small Khovanov-related CSS code through an explicit construction, and
reproduce its claimed parameters and logical structure.

### Not included yet

- A scalable general-purpose Khovanov-homology engine
- Arbitrary knot or link parsing
- Every coefficient ring or torsion phenomenon
- A claim that Khovanov-derived codes outperform established code families
- A claim that every Khovanov operation produces a useful logical gate

---

## Beyond v0.6.0

After these milestones, the project can compare the code families,
transformations, decoders, and logical operations using reproducible
benchmarks. That evidence can support a larger technical report or research
publication focused on questions such as:

- Which quantities are genuine topological or homological invariants
- Which properties depend on the chosen chain-level realization
- When transformations improve or degrade physical code parameters
- How geometric and cohomological constructions of logical operations relate
- Whether new examples justify broader abstractions or optimized tooling

A future `v1.0.0` should wait until the project has a stable public API and a
clear supported scope. Finishing the research milestones does not by itself
require declaring API stability.

## Keeping the roadmap current

When planning a version:

1. Confirm that the mathematical prerequisites are ready
2. Split the work into bounded GitHub issues with acceptance criteria
3. Record dependencies within the active milestone and agree on ownership and
   review responsibilities
4. Separate required release outcomes from exploratory questions
5. Split a version when evidence shows that a question needs its own release,
   agreeing on any changes to scope, numbering, and publication order
6. Keep implementation details in issues rather than duplicating them here

[V02-01]: https://github.com/clausia/homoloqode/issues/23
[V02-02]: https://github.com/clausia/homoloqode/issues/24
[V02-03]: https://github.com/clausia/homoloqode/issues/25
[V02-04]: https://github.com/clausia/homoloqode/issues/26
[V02-05]: https://github.com/clausia/homoloqode/issues/27
[V02-06]: https://github.com/clausia/homoloqode/issues/28
[V02-07]: https://github.com/clausia/homoloqode/issues/29
[V02-08]: https://github.com/clausia/homoloqode/issues/30
[V02-09]: https://github.com/clausia/homoloqode/issues/31
[V02-10]: https://github.com/clausia/homoloqode/issues/32
[V02-11]: https://github.com/clausia/homoloqode/issues/33
[V02-12]: https://github.com/clausia/homoloqode/issues/34
