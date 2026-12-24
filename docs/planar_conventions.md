# Planar surface-code conventions

This mathematical specification defines the unrotated square planar code family used in homoloQode. It defines the cell labels, relative bases, checks, logical classes, and boundary syndromes used to build the geometry and the independent reference examples. All vector spaces and calculations below are over $\mathbb F_2$.

## Ambient patch and labelled cells

The parameter $d$ is an integer with $d\geq2$. Let $K$ be a rectangular grid of cells that forms a disk. It has $d$ columns of vertices and $d+1$ rows of vertices. Coordinates increase to the right and upwards. The full grid has the following cells.

| Cell | Label | Coordinate range | Geometry |
|---|---|---|---|
| Vertex | `v[x,y]` | $0\leq x < d$, $0\leq y\leq d$ | $(x,y)$ |
| Horizontal edge | `e_h[x,y]` | $0\leq x < d-1$, $0\leq y\leq d$ | $(x,y)\to(x+1,y)$ |
| Vertical edge | `e_v[x,y]` | $0\leq x < d$, $0\leq y < d$ | $(x,y)\to(x,y+1)$ |
| Face | `f[x,y]` | $0\leq x < d-1$, $0\leq y < d$ | Unit square with lower-left vertex $(x,y)$ |

A face boundary follows this closed path counterclockwise. Keep the signs to record the edge orientations.

$$
\partial f[x,y] = e_h[x,y]+e_v[x+1,y]-e_h[x,y+1]-e_v[x,y]
$$

The signs are equal modulo two. For example, `f[0,0]` follows `e_h[0,0]`, `e_v[1,0]`, the reverse of `e_h[0,1]`, and the reverse of `e_v[0,0]`. This defines the face boundary before the generator is implemented.

Order vertices by increasing $y$, then $x$. Apply the same rule within the horizontal edges, vertical edges, and faces. List all horizontal edges before all vertical edges. Keep this order when selecting a subset. Use edge midpoints to plot qubits and face centres to plot Z checks. Use vertex coordinates to plot X checks.

## Boundary subcomplex and corner membership

Use named sides in the tuple order `bottom`, `top`, `left`, `right`. Within each side, keep vertices and edges in their full-grid order.

| Side | Type | Vertices | Edges |
|---|---|---|---|
| `bottom` | rough | `v[x,0]`, $0\leq x < d$ | `e_h[x,0]`, $0\leq x < d-1$ |
| `top` | rough | `v[x,d]`, $0\leq x < d$ | `e_h[x,d]`, $0\leq x < d-1$ |
| `left` | smooth | `v[0,y]`, $0\leq y\leq d$ | `e_v[0,y]`, $0\leq y < d$ |
| `right` | smooth | `v[d-1,y]`, $0\leq y\leq d$ | `e_v[d-1,y]`, $0\leq y < d$ |

Let $A$ be the union of the bottom and top sides, including their vertices. These are two disjoint contractible components. Every corner belongs to $A$. It also appears in the record for the smooth side that meets it. The side records therefore share corner vertices. To form $A$, take the union of the bottom and top cell labels and keep their full-grid order.

The boundary names follow the endpoint rule. A primal Z string may end on a rough side without an X check at that endpoint. A dual X string may end on a smooth side without a Z check at that endpoint. Use these rules when comparing figures or conventions from other references.

Bravyi and Kitaev call the boundary where primal strings can end the $x$-boundary $V$. They call the boundary where dual strings can end the $z$-boundary $V^*$. Here these are the rough and smooth boundaries, respectively.
[Quantum codes on a lattice with boundary](https://arxiv.org/html/quant-ph/9811052).

For $d=3$, the following drawing shows the full grid. The symbol `o` denotes a vertex in $A$ and `*` denotes a retained vertex. Dotted horizontal edges belong to $A$. Solid edges carry qubits.

```text
                  top (rough)
          x=0       x=1       x=2
     y=3   o.........o.........o
           |         |         |
     y=2   *---------*---------*
           |         |         |
     y=1   *---------*---------*
           |         |         |
     y=0   o.........o.........o
                 bottom (rough)

      left (smooth)        right (smooth)
```

A vertical edge next to a corner remains a physical qubit. Its corner vertex is removed from the X-check basis even though it also belongs to the smooth-side record. Horizontal rough-side edges have no physical qubit.

## Relative chains and check matrices

Let $q_i:C_i(K)\to C_i(K,A)$ be the quotient map, where

$$
C_i(K,A)=C_i(K)/C_i(A)
$$

Since $A$ is a subcomplex, $\partial_i C_i(A)\subseteq C_{i-1}(A)$. Changing $c$ by a chain in $A$ changes its boundary by a chain in $A$. Thus $\partial_i^{\rm rel}[c]=[\partial_i c]$ is well defined on the quotient. The identity $\partial_1\partial_2=0$ on $K$ gives

$$
\partial_1^{\rm rel}\partial_2^{\rm rel}[c]
=[\partial_1\partial_2c]=0
$$

The relative bases use the following cells from the full grid.

| Degree | Retained basis | Cells in $A$ |
|---|---|---|
| $C_0(K,A)$ | `v[x,y]`, $0\leq x < d$, $1\leq y < d$ | All vertices at $y=0,d$ |
| $C_1(K,A)$ | `e_h[x,y]`, $0\leq x < d-1$, $1\leq y < d$, followed by every `e_v[x,y]` | Horizontal edges at $y=0,d$ |
| $C_2(K,A)$ | Every face | None |

To obtain $d_1^{\rm rel}$ from the ambient $d_1$, delete the rough-vertex rows and rough-horizontal-edge columns. To obtain $d_2^{\rm rel}$, delete the rough-horizontal-edge rows and keep every face column. The same retained edge order is used in both maps. These maps come from the subcomplex quotient. Their composition is zero, including for faces whose boundary loses an edge in the quotient.

Equivalently, the relative boundaries of retained edges are

$$
\begin{aligned}
\partial_1^{\rm rel}e_h[x,y]&=v[x,y]+v[x+1,y]\\
\partial_1^{\rm rel}e_v[x,y]&=
\begin{cases}
v[x,1]&y=0\\
v[x,y]+v[x,y+1]&1\leq y < d-1\\
v[x,d-1]&y=d-1
\end{cases}
\end{aligned}
$$

For a face, keep the two vertical edges in its boundary. Keep each horizontal edge only when its row satisfies $1\leq y < d$. Each face in the bottom or top row therefore has a relative boundary of weight three. Other faces have boundaries of weight four. At $d=2$, both face rows are boundary rows.

Write $m=d(d-1)$ and $n=d^2+(d-1)^2$. Use column vectors, as in the existing architecture. The matrix shapes and CSS convention are

$$
\begin{aligned}
d_1^{\rm rel}&\in\mathbb F_2^{m\times n},&
d_2^{\rm rel}&\in\mathbb F_2^{n\times m}\\
H_X&=d_1^{\rm rel},&H_Z&=(d_2^{\rm rel})^T\\
H_XH_Z^T&=0&
\end{aligned}
$$

A vertex X check contains all retained edges that meet that vertex. Checks on the left and right sides have weight three. Other vertex checks have weight four. Rows follow retained vertex order in $H_X$ and face order in $H_Z$. Qubit columns follow retained edge order in both matrices. The corresponding `ChainComplex2D` labels are `c0_labels`, `c1_labels`, and `c2_labels`. These become `x_check_labels`, `qubit_labels`, and `z_check_labels` under `to_css_code()`. See [the architecture conventions](architecture.md#ordering-and-xz-conventions).

For implementation, the zero-based indices are

$$
\begin{aligned}
i(v[x,y])&=(y-1)d+x\\
j(e_h[x,y])&=(y-1)(d-1)+x\\
j(e_v[x,y])&=(d-1)^2+yd+x\\
r(f[x,y])&=y(d-1)+x
\end{aligned}
$$

Each formula uses the retained ranges in the table above. When selecting a subcomplex, include both endpoints of each selected edge and the full boundary of each selected face. This includes cells whose incidences cancel modulo two. It follows the labelled-cell model of `CellComplex2D`.

## Number of qubits and homology

The ambient cell counts and the cells in $A$ give

$$
\begin{aligned}
|K_0|&=d(d+1)& |A_0|&=2d\\
|K_1|&=(d-1)(d+1)+d^2=2d^2-1& |A_1|&=2(d-1)\\
|K_2|&=d(d-1)& |A_2|&=0
\end{aligned}
$$

The relative complex has dimensions $(m,n,m)$ in degrees $(0,1,2)$. The number of physical qubits is

$$
n=|K_1|-|A_1|=2d^2-2d+1=d^2+(d-1)^2
$$

The disk $K$ is contractible and $A$ has two contractible components. The long exact homology sequence of the pair contains

$$
0=H_1(K)\longrightarrow H_1(K,A)\longrightarrow
H_0(A)\xrightarrow{\iota_*}H_0(K)\longrightarrow H_0(K,A)
\longrightarrow0
$$

Here $\iota_*:\mathbb F_2^2\to\mathbb F_2$ sends $(a,b)$ to $a+b$. The map is surjective and its kernel has dimension one. It follows that $H_1(K,A)\cong\mathbb F_2$ and $H_0(K,A)=0$. The earlier part of the sequence has $H_2(K)=0$ and $H_1(A)=0$. It also gives $H_2(K,A)=0$.

Therefore $d_1^{\rm rel}$ has rank $m$. The map $d_2^{\rm rel}$ is injective and also has rank $m$. Both check families are independent. The number of logical qubits is

$$
k=n-\operatorname{rank}H_X-\operatorname{rank}H_Z=n-2m=1
$$

This derives the number of logical qubits without computing matrix ranks in software.

## Dual geometry and logical classes

Represent a dual vertex by the centre of each face. Crossing a retained edge gives the following dual connections.

- A horizontal edge `e_h[x,y]` joins the dual vertices `f[x,y-1]` and `f[x,y]`.
- An interior vertical edge `e_v[x,y]`, $1\leq x < d-1$, joins `f[x-1,y]` and `f[x,y]`.
- `e_v[0,y]` connects `f[0,y]` to the left smooth boundary, and `e_v[d-1,y]` connects `f[d-2,y]` to the right smooth boundary.

Keep the left and right sides separate in the dual picture. A dual path ending on either side has no face check beyond that endpoint. At the top and bottom, the horizontal edges that would let a dual path leave the patch are in $A$. Thus a dual path approaching a rough side still has a face syndrome at its endpoint. An X support with zero syndrome is a relative cocycle in the primal complex. In the dual picture, it is a relative cycle whose endpoints can lie on the smooth sides. This picture uses the same qubits and checks already represented by `ChainComplex2D`.

For each $0\leq x < d$, let the primal column $z_x$ have support

$$
\operatorname{supp}(z_x)=\{e_v[x,y]:0\leq y < d\}
$$

It connects bottom to top and has $d$ edges. Its ambient boundary is the sum of its two rough endpoints. Both are zero in the quotient. Therefore $H_Xz_x=0$. For adjacent columns, $z_x+z_{x+1}$ is the relative boundary of the strip of faces $\{f[x,y]:0\leq y < d\}$. All columns represent the same homology class.

For each $0\leq y < d$, let the dual row $x_y$ have physical support

$$
\operatorname{supp}(x_y)=\{e_v[x,y]:0\leq x < d\}
$$

It joins the left and right smooth sides and crosses $d$ vertical qubits. Every face contains zero or two selected edges, so $H_Zx_y=0$. Adjacent rows differ by the sum of the vertex X checks at height $y+1$, since horizontal incidences cancel. All rows represent the same cohomology class.

Each row and column share only the qubit `e_v[x,y]`, giving $x_y^Tz_x=1$. A boundary $z=H_Z^Ta$ has zero pairing with every $x_y\in\ker H_Z$. An X stabilizer $x=H_X^Tb$ has zero pairing with every $z_x\in\ker H_X$. The pairing of one proves that both representatives are nontrivial logicals. Their Pauli operators anticommute. Choose $z_0$ and $x_0$ as the reference logical Z and X. The quotient spaces are

$$
Z_{\rm logical}=\ker H_X/\operatorname{im}H_Z^T,
\qquad
X_{\rm logical}=\ker H_Z/\operatorname{im}H_X^T
$$

### Distance for the whole family

The explicit representatives show $d_Z\leq d$ and $d_X\leq d$. Since each logical quotient has dimension one, any nontrivial logical Z differs from $z_0$ by a Z stabilizer. Its pairing with every $x_y$ is one. The $d$ row supports are pairwise disjoint. The logical Z must therefore contain at least one qubit from each row. This proves $d_Z\geq d$.

Similarly, every nontrivial logical X has pairing one with all $z_x$. The $d$ column supports are pairwise disjoint. This proves $d_X\geq d$. Hence

$$
[[n,k,d_{\rm code}]]=[[d^2+(d-1)^2,1,d]],\qquad d_X=d_Z=d
$$

For a mixed Pauli logical, at least one component represents a nontrivial class. Its support is a subset of the full Pauli support. The mixed Pauli operator therefore also has weight at least $d$.

## Small reference patches

These lists use the exact zero-based order of the matrices and syndrome vectors. For either size, the coordinate ranges and face boundary rule above define all cells in the full grid.

### Distance two

The ambient patch has six vertices, seven edges, and two faces. Remove `v[0,0]`, `v[1,0]`, `v[0,2]`, `v[1,2]`, `e_h[0,0]`, and `e_h[0,2]`. The ordered relative labels are

```text
c0 / X checks: v[0,1], v[1,1]
c1 / qubits:   e_h[0,1], e_v[0,0], e_v[1,0], e_v[0,1], e_v[1,1]
c2 / Z checks: f[0,0], f[0,1]
```

The check matrices are

$$
H_X=\begin{pmatrix}1&1&0&1&0\\1&0&1&0&1\end{pmatrix},
\qquad
H_Z=\begin{pmatrix}1&1&1&0&0\\1&0&0&1&1\end{pmatrix}
$$

Both have rank two, giving $n=5$, $k=1$. Reference logical supports are $\operatorname{supp}(z_0)=\{1,3\}$ and $\operatorname{supp}(x_0)=\{1,2\}$. Their single shared index is 1. The family proof gives $d_Z=d_X=2$, hence $[[5,1,2]]$.

### Distance three

The ambient patch has twelve vertices, seventeen edges, and six faces. Remove the six vertices in rows $y=0,3$ and the four horizontal edges in those rows. The relative labels are

```text
c0 / X checks: v[0,1], v[1,1], v[2,1], v[0,2], v[1,2], v[2,2]
c1 / qubits:   e_h[0,1], e_h[1,1], e_h[0,2], e_h[1,2],
              e_v[0,0], e_v[1,0], e_v[2,0],
              e_v[0,1], e_v[1,1], e_v[2,1],
              e_v[0,2], e_v[1,2], e_v[2,2]
c2 / Z checks: f[0,0], f[1,0], f[0,1], f[1,1], f[0,2], f[1,2]
```

The tables list the column indices where each row has a one. All other entries are zero.

| X-check row | Label | Support in $H_X$ |
|---|---|---|
| 0 | `v[0,1]` | 0, 4, 7 |
| 1 | `v[1,1]` | 0, 1, 5, 8 |
| 2 | `v[2,1]` | 1, 6, 9 |
| 3 | `v[0,2]` | 2, 7, 10 |
| 4 | `v[1,2]` | 2, 3, 8, 11 |
| 5 | `v[2,2]` | 3, 9, 12 |

| Z-check row | Label | Support in $H_Z$ |
|---|---|---|
| 0 | `f[0,0]` | 0, 4, 5 |
| 1 | `f[1,0]` | 1, 5, 6 |
| 2 | `f[0,1]` | 0, 2, 7, 8 |
| 3 | `f[1,1]` | 1, 3, 8, 9 |
| 4 | `f[0,2]` | 2, 10, 11 |
| 5 | `f[1,2]` | 3, 11, 12 |

Both matrices have rank six. Reference logical Z has support $\{4,7,10\}$ and logical X has support $\{4,5,6\}$. Their only intersection is index 4. Together with the distance proof, this gives $[[13,1,3]]$.

## Boundary syndrome examples

For column error supports $e_X,e_Z$, follow the project convention

$$
s_X=H_Xe_Z,\qquad s_Z=H_Ze_X
$$

`CSSSyndrome.x_checks` is $s_X$ and `CSSSyndrome.z_checks` is $s_Z$. The following table uses the distance-three patch. Listed check supports give all positions with value one. The other syndrome component is zero.

| Pauli | Physical error support | Nonzero check labels | Nonzero indices | Interpretation |
|---|---|---|---|---|
| Z | `e_v[1,0]` | `v[1,1]` | $s_X$: 1 | The endpoint at bottom rough vertex `v[1,0]` is absorbed, and the bulk endpoint remains. |
| Z | `e_v[0,1]` | `v[0,1]`, `v[0,2]` | $s_X$: 0, 3 | Both primal endpoints on the left smooth side remain X checks. |
| X | `e_v[0,1]` | `f[0,1]` | $s_Z$: 2 | The dual endpoint on the left smooth side is absorbed. |
| X | `e_h[0,1]` | `f[0,0]`, `f[0,1]` | $s_Z$: 0, 2 | The bottom-row face remains a Z check. Leaving through `e_h[0,0]` would require a removed qubit. |
| Z | `e_v[0,0]` | `v[0,1]` | $s_X$: 0 | The lower-left corner is in $A$, so its primal endpoint is absorbed. |
| X | `e_v[0,0]` | `f[0,0]` | $s_Z$: 0 | The dual edge ends at the left smooth side. The bottom face check is still present. |
| Z | All `e_v[0,y]`, $0\leq y < 3$ | None | None | A complete rough-to-rough logical string has zero syndrome. |
| X | All `e_v[x,0]`, $0\leq x < 3$ | None | None | A complete smooth-to-smooth logical string has zero syndrome. |

For distance two, use the five-qubit order listed above. `Z(e_v[0,0])` gives $s_X=(1,0)^T$ and `X(e_v[0,0])` gives $s_Z=(1,0)^T$. `Z(e_h[0,1])` gives $s_X=(1,1)^T$ and `X(e_h[0,1])` gives $s_Z=(1,1)^T$. The full logical strings have zero syndrome in each case.

## Review checklist

Use the labelled examples above to review these conventions. Claudia and Amey still need to review them together. Check the following items before implementing this convention in the planar generator.

- Trace `f[0,0]` through the absolute and relative boundary maps and verify cancellation at the two retained vertices for $d=2$.
- Confirm the side tuple, shared corners in the side records, and the retained basis and syndrome order for both reference sizes.
- Check the primal and dual endpoint rules against the single-error examples.
- Check that adjacent columns differ by face boundaries and adjacent rows differ by vertex checks. Then check their single intersection and the distance proof using disjoint rows and columns.

## References

This document defines the project's coordinates and cell labels for homological surface codes with two boundary types. The derivations and small matrices given here guide the implementation and tests for this code family.

- Bravyi and Kitaev describe lattice codes with boundary and logical operators through relative homology. [Quantum codes on a lattice with boundary](https://arxiv.org/abs/quant-ph/9811052).
- Dennis, Kitaev, Landahl and Preskill develop the surface-code and topological-memory framework. [Topological quantum memory](https://arxiv.org/abs/quant-ph/0110143).
- Project matrix and syndrome conventions are recorded in [Architecture](architecture.md#core-pipeline) and the [Glossary](glossary.md#homological-css-code).
