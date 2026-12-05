# Spin Networks and Quantum Gravity

- **Authors:** Carlo Rovelli, Lee Smolin
- **arXiv:** [gr-qc/9505006](https://arxiv.org/abs/gr-qc/9505006) (first posted 1995-05-04)
- **Journal:** Phys.Rev. D52 (1995) 5743-5759 — DOI [10.1103/PhysRevD.52.5743](https://doi.org/10.1103/PhysRevD.52.5743)
- **Local PDF:** [1995-rovelli-smolin-spin-networks.pdf](1995-rovelli-smolin-spin-networks.pdf)

## Abstract

We introduce a new basis on the state space of non-perturbative quantum gravity. The states of this basis are linearly independent, are well defined in both the loop representation and the connection representation, and are labeled by a generalization of Penrose's spin netoworks. The new basis fully reduces the spinor identities (SU(2) Mandelstam identities) and simplifies calculations in non-perturbative quantum gravity. In particular, it allows a simple expression for the exact solutions of the Hamiltonian constraint (Wheeler-DeWitt equation) that have been discovered in the loop representation. Since the states in this basis diagnolize operators that represent the three geometry of space, such as the area and volumes of arbitrary surfaces and regions, these states provide a discrete picture of quantum geometry at the Planck scale.

## Full text — extracted from PDF

> **Warning:** no LaTeX source was available; this text came from `pdftotext`, so equations may be garbled. Check the PDF for any formula.

````text
CGPG-95/4-4




                             Spin Networks and Quantum Gravity
                                                Carlo Rovelli and Lee Smoliny
                             Department of Physics, University of Pittsburgh, Pittsburgh, Pa15260
                           y Center for Gravitational Physics and Geometry, Department of Physics




gr-qc/9505006 4 May 1995
                                Pennsylvania State University, University Park, Pa16802-6360
                                                              and
                                   School of Natural Science, Institute for Advanced Study,
                                                     Princeton, NJ 08540

                                                           April 24, 1995



                                                             Abstract
                           We introduce a new basis on the state space of non-perturbative quantum
                           gravity. The states of this basis are linearly independent, are well de ned
                           in both the loop representation and the connection representation, and are
                           labeled by a generalization of Penrose's spin networks. The new basis fully
                           reduces the spinor identities (SU(2) Mandelstam identities) and simpli es
                           calculations in non-perturbative quantum gravity. In particular, it allows
                           a simple expression for the exact solutions of the Hamiltonian constraint
                           (Wheeler-DeWitt equation) that have been discovered in the loop represen-
                           tation. Since the states in this basis diagonalize operators that represent the
                           three geometry of space, such as the area and volumes of arbitrary surfaces
                           and regions, these states provide a discrete picture of quantum geometry at
                           the Planck scale.


                            rovelli@vms.cis.pitt.edu, y smolin@phys.psu.edu
1 Introduction
The loop representation [1, 2] is a formulation of quantum eld theory suit-
able when the degrees of freedom of the theory are given by a gauge eld,
or a connection. This formulation has been used in the context of contin-
uum and lattice gauge theory [3], and it has found a particularly e ective
application in quantum gravity [2, 4], because it allows a description of the
di eomorphism invariant quantum states in terms of knot theory [2, 5], and,
at the same time, because it partially diagonalizes the quantum dynamics of
the theory, leading to the discovery of solutions of the dynamical constraints
[2, 6]. Recent results in quantum gravity based on the loop representation
include the construction of a nite physical Hamiltonian operator for pure
gravity [7] and fermions [8], the computation of the physical spectra of area
[9] and volume [10], and the developement of a perturbation scheme that
may allow transition amplitudes to be explicitely computed [7, 11, 12]. A
mathematically rigorous formulation of quantum eld theories whose con g-
uration space is a space of connections, inspired by the loop representation,
has been recently developed [13, 14] and the kinematics of the theory is now
on a level of rigor comparable to that of constructive quantum eld theory
[15]. This approach has also produced interesting mathematical spin-o 's
such as the construction of di eomorphism invariant generalised measures
on spaces of connections [14] and could be relevant for a constructive eld
theory approach to non-abelian Yang-Mills theories.
    Applications of the loop representation, however, have been burdened by
complications arising from two technical nuisances. The rst is given by the
Mandelstam identities, because of which the loop states are not independent
and form an overcomplete basis. The second is the presence of a certain sign
factor in the de nition of the fundamental loop operators T n for n > 1. This
sign depends on the global connectivity of the loops on which the operator
acts and obstructs a simple local graphical description of the operator's
action. In this work, we describe an elegant way to overcome both of these
complications. This comes from using a particular basis, which we denote
as spin network basis, since it is related to the spin networks of Penrose [16].
The spin network basis has the following properties.
     i. It solves the Mandelstam identities.
     ii. It allows a simple and entirely local graphical calculus for the T n
       operators.

                                       2
    iii. It diagonalises the area and volume operators.
The spin network basis states, being eigenstates of operators that correspond
to measurement of the physical geometry, provide a physical picture of the
three dimensional quantum geometry of space at the Planck-scale level.
    The main idea behind this construction, long advocated by R. Loll [17],
is to identify a basis of independent loop states in which the Mandelstam
identities are completely reduced. We achieve such a result by exploiting the
fact that all irreducible representations of SU (2) are built by symmetrized
powers of the fundamental representation. We will show that in the loop
representation this translates into the fact that we can suitably antisym-
metrize all loops overlapping each other, without loosing generality. More
precisely, the (suitably) antisymmetrized loop states span, but do not over
span, the kinematical state space of quantum gravity.
    The independent basis states constructed in this way turn out to be
labelled by Penrose's spin networks [16], and by a direct generalization of
these. A spin network is a graph whose links are \colored" by integers sat-
isfying simple relations at the intersections. Roger Penrose introduced spin
networks in a context unrelated to the present one; remarkably, however,
his aim was to explore a quantum mechanical description of the geometry
of space, which is the same ambition that underlies the loop representation
construction.
    The idea of using a spin network basis has appeared in other contexts in
which holonomy of a connection plays a role, including lattice gauge theory,
[18, 19] and topological quantum eld theory [20, 21, 22, 23, 24, 25]. The
use of this basis in quantum gravity has been suggested previously [26], but
its precise implementation had to await resolution of the sign diculties
mentioned above. Here, these diculties are solved by altering a sign in
the relation between the graphical notation of a loop and the corresponding
quantum state. This modi ed graphical notation for the loop states allows
us to reduce the loop states to the independent ones by simply antisym-
metrizing overlapping loops.
    The spin-network construction has already suggested several directions
of investigation, which are being pursued at the present time. The fact that
it diagonalizes the operator that measures the volume of a spatial slice [10]
gives us a physical picture of a discrete quantum geometry and also makes
the spin network basis useful for perturbation expansions of the dynamics of
general relativity, as described in [7, 11, 12]. It has also played a role in the
mathematically rigorous investigations of refs. [15, 27]. Another intriguing

                                       3
suggestion is the possibility of considering q deformed spin-networks, on
which we will comment in the conclusion.
    The details of the application of the spin network basis to the diagonal-
ization of the volume and area operators have been described in an earlier
paper [10]. The primary aim of this paper is to give an introduction to
the spin network basis and to its use in nonperturbative quantum gravity.
We emphasize the details of its construction, at a level of detail and rigor
that we hope will be useful for practical calculations in quantum gravity.
No claims are made of mathematical rigor; for that we point the reader to
the recent works by Baez [28] and Thiemann [27], where the spin network
basis is put in a rigorous mathematical context. Finally, we note that in this
paper we work with SL(2; C ) (or SU (2)) spinors, which are relevant for the
application to quantum gravity, but a spin network basis such as the one we
describe exists for all compact gauge groups [28].
    This paper is organized as follows. In the next section we brie y explain
the two problems that motivate the use of the spin network basis. This leads
to section 3, in which we provide the de nition of spin network states in the
loop representation. In section 4, we describe the spin network states as
they appear in the connection representation [29]. The proof that the spin
network states do form a basis of independent states may then be given in
section 5. Following this, in section 6, we review the general structure of the
transformation theory (in the sense of Dirac) between the loop representa-
tion and the connection representation. The use of the spin network basis
considerably simpli es the transformation theory, as we show here. Simi-
larly, old results on the existence of solutions to the hamiltonian constraint
and exact physical states of quantum gravity may be expressed in a simpler
way in terms of the spin network basis. Its use makes it unnecessary to
explicitly compute the extensions of characteristic states of nonintersecting
knots to intersecting loops, as described in [2, 26]1 .
    Finally, an important side result of the analysis above is that it indicates
how to modify the graphical calculus in loop space in order to get rid of the
annoying non-locality due to the dependence on global rooting. The new
notation that allows a fully local calculus is de ned in section 7. The paper
closes with a brief summary of the results in section 8, and with a short
   1 These characteristic states were previously de ned to be equal to one on the knot
class of a non-intersecting loop, zero on all other non-intersecting loops, with an extension
to the classes of intersecting loops de ned by solving the Mandelstam identities [2, 26].
Now they may be succinctly described as being equal to one on one element of the spin
network basis and zero on all the others.

                                             4
appendix in which we discuss the details of the construction of higher than
trivalent vertices.

2 De nition of the problem
The loop representation is de ned by the choice of a basis of bra states h j
on the state space of the quantum eld theory. These states are labelled by
loops . By a loop, we mean here a set of a nite number of single loops;
by a single loop, we mean a piecewise smooth map from the circle S 1 into
the space manifold. The loop basis is characterised (de ned) by the action
on this basis of a complete algebra of observables [2]. A quantum states j i
is represented in this basis by the loop space function
                                   ( ) = h j i:                            (1)
For detailed introductions and notation we refer to [26, 29, 30]. As shown in
[1, 2], the functions ( ) that represent states of the system must satisfy a
set of linear relations, which we denote as the Mandelstam relations. These
code, among other things, the structure group ofR the Ashtekar's connection
[31] A of the classical theory. Let U (A) = exp A be the parallel propa-
gator matrix, or holonomy, of the connection A along the curve , and let
T [A; ] = TrU (A) be its trace. Then the Mandelstam relations are de ned,
for the present purposes, as follows[13]. For every set of loops 1 ; ::: N and
complex numbers c1 ; :::; cN such that
                              X
                                  ck T [A; k ] = 0                          (2)
                              k
holds for all (smooth) connections A, the states ( ) must satisfy
                             X
                                 ck ( k ) = 0:                             (3)
                               k
It follows that the states of the bra basis h j are not independent (as linear
functionals on the ket state space), but satisfy the identities
                                 X
                                    ck h k j = 0:                          (4)
                                   k
The basis h j is therefore overcomplete. Let us from now on concentrate
on the SL(2; C ) case. There are two cases of the relation (4) that are

                                       5
particularly interesting. The rst one yields the spinor identitity, or proper
SL(2; C ) Mandelstam identy: Given any two SL(2; C ) matrices A and B ,
the following holds between the traces we can construct in terms of them.
                 Tr(A)Tr(B ) Tr(AB ) Tr(AB 1) = 0:                         (5)
Let and be two loops that intersect in a point p. Let  and  1 be
the two loops that are obtained by starting at p, going around and then
around either or 1 , so that U  = U U and U  1 = U (U ) 1 Then
(5) implies that for every A,
                T [A; [ ] T [A;  ] T [A;                1 ] = 0:         (6)
Therefore, we have
                      h [ j h  j h              1 j = 0:                 (7)
The second example which is easily seen deriving from (4) is the retracing
identity
                              h   1 j = h j;                              (8)
where is an open segment with an end point on the loop (a \tail"). In
earlier work [2] it has been assumed that all identities (4) can be derived
from the two relations (7) and (8). We are not aware of any complete proof,
or of a counterexample of this conjecture.
    The redundancy introduced in the loop representation by the Mandel-
stam identities is cumbersome. It is not the spinor identity by itself, nor the
retracing identity by itself that create much complications, since the rst
could be solved by simply choosing a list of independent intersections, and
the second by discarding all loops with \tails" from the theory. It is the
combination of the two relations which makes it dicult to isolate a set of
independent loop functionals. To see this, consider two loops and that
do not intersect. At rst sight, one would say that these are not a ected by
the spinor relation, but they are. To see how, consider an open segment
with one end on and one end on . Combining (7) and (8) we have
             h [ j h              1j   h        1      1j = 0:       (9)
So that even non-intersecting multiple loop state enters the Mandelstam


                                      6
identities. Equation (9) can be represented graphically as

                       -                    -                   = 0
                                                                     .
                                                                         (10)
    The problem that we consider in this paper is to nd a basis of states
hsj that are fully independent, so that no linear combination of them can be
set to zero using the identities (4). Such a basis will be de ned in section
3, and the proof of indipendence given in section 5. The rest of this section
describes the motivations underlying the de nitions in section 3.
2.1 The sign diculty
There is a natural strategy for getting rid of the redundancy expressed in
eq. (10), which we are now going to describe. This strategy, however, is
obstructed by a sign diculty, which previously prevented its complete im-
plementation. The natural strategy is to get rid of the degeneracy by anti-
symmetrizing all lines running parallel to each other. For instance, out the
tree loop states involved in relation (9), we may pick the two independent
states

           i)



          ii)                  =                  -
                                                                 ,
                                                                       (11)
where we have indicated antisymmetrization by a wiggly line. Since the
symmetric combination h    1 j + h   1  1j is equal to h [ j
by equation (9), the two states above exhaust all possible independent loop
states that can be constructed out of three original states. This procedure
should be combined with some suitable restriction to the independent inter-
sections.

                                     7
     Let us introduce some terminology. We denote a set of loop segments
that fully overlap as a \rope", and we call the number of loops that form
it, without regard to orientation, the \order of the rope". Thus and 1
form a rope of order two in the second and third states in ii) above. Given
an intersection point p of the loop (a point on the support of the loop where
this support fails to be a submanifold of ), we denote the number of ropes
that emerge from p as the order of the intersection; and we say that a loop
is n valent if it has intersections of order at most n. To begin with, we
shall only consider trivalent loops. For instance, in the example above the
intersection between and in the loop    1 is trivalent because and
    1 form a single set of overlapping loop segments (a single rope) emerging
from the intersection. We will deal with non-trivalent intersections in the
Appendix.
     We may hope to reduce the degeneracy by replacing every overlapping
segment with a suitable antisymmetrized combination, plus \tails" that can
be got rid of by means of the retracing identity. In the example considered
above, for instance, we can reduce the state h    1 j to a linear
combination of the two states de ned in (11) as follows


               = 1/2 {        -      } +     1/2 {      +       } =




            = 1/2         + 1/2      =




            = 1/2         + 1/2
                                                                  .
                                                                     (12)
So we may hope that any time we have two parallel lines, we could use the


                                     8
spinor identity as follows

               = 1/2 {         -        } +     1/2 {       +      } =

                = 1/2          + 1/2        =


               = 1/2           + 1/2                               .
                                                                     (13)
   Unfortunately, this does not work. To understand why, consider a loop
  and an open segment that starts and ends in two di erent points of .
Denote by 1 and 2 the two segments in which the two intersections with
 partition . Then we have, due to the spinor and retracing identities
                h j h 1      1[
                                   1   j + h 1   1  j = 0;             (14)
namely
                        -               +                   = 0
                                                                       .
                                                                        (15)
If we want to pick two independent linear combinations, we have to chose the
symmetric combination h j + h 1  1 [ 1  j, and not the antisymmetric
one as before. Namely, we have to choose

    i)




                                                                          .
   ii)                                                  +

                                                                           (16)
Thus, to pick the independent combination of loop states, we have to anti-
symmetrize the rope in one case, but we have to symmetrize it in the other
case. In general, the choice between symmetrization and antisymmetriza-
tion can only be worked out by writing out explicitly the full pattern of
rootings in the multiple loop. In other words, equation (13) is in general
wrong if taken as a calculation rule that can be used in dealing with any loop

                                        9
state. More precisely: at every intersection, the spinor identity provides a
linear relation between the three multiple loops obtained by replacing the
intersection with the three possible rootings through the loop


                      +
                      -                          +
                                                 -              = 0
                                                                  ,
                                                                          (17)
but the sign in front of each term depends on the global rooting of the loops.
    There is a simple way out of this diculty, which does allow us to get
rid of the spinor identities among trivalent loops simply by antisymmetriza-
tion. In order to determine the correct signs of the various terms in eq.
(17), we have to take the global rooting into account. There are only three
possibilities:

                                   +         -        = 0



                               -             -        = 0




                           -                +         = 0
                                                            .
                                                                        (18)
The signs derive immediately from eq.(7). Now, the way out of the sign
diculty is provided by the following observation. If we multiply each term
  of the linear combinations in eq. (18) by the sign-factor
                                        = ( 1)n( )                      (19)
where n( ) is the number of single loops in the term , we obtain the




                                           10
following relations.

                           ε        +ε         +ε       = 0



                       ε       +ε             +ε        = 0




                   ε           +ε             +ε         = 0
                                                          .
                                                                           (20)
    Thus, if we multiply all terms by ( 1)n( ) , we can use the algebra of eq.
(13), and therefore reduce every overlapping loop to fully antisymmetrized
terms plus terms where two overlapping disappear by means of the retracing
identity. In other words, the indipendent states must be constructed by fully
antisimmetrizing the segments along the ropes and multiplying the resulting
terms by ( 1)n( ) .
    Let us study the set of states determined in this way. It is easy to
convince oneself that if the three ropes adjacent to a trivalent node are com-
pletely symmetrized, then the rootings of the single loop-segments through
the intersection are uniquely determined. It follows that the (trivalent)
states that we have obtained by antisymmetrizing the ropes are fully deter-
mined solely by their support, the order of each rope and an overall sign.
Equivalently, they are determined by a trivalent graph (the support), with
integers assigned to each link (the order of the rope), plus an orientation of
the graph. Furthermore, the orders of the three ropes adjacent to a given
node are constrained to satisfy some relations among themselves. First, we
can assume that no loop through the node can go back to the rope it comes
from (otherwise we can retrace it away). Thus there are three sets of loops
that run through a trivalent intersection: the ones rooted from the rst to
the second rope (let's say we have a of them), the ones rooted from the
second to the third rope (b of them), and the ones rooted from the third to
the rst rope (c of them). It follows that the order of the three ropes are,
respectively:
                      p = c + a; q = a + b; r = b + c:                     (21)

                                         11
The three numbers a; b and c are arbitrary positive integers, but not so the
orders p; q and r of the adjacent ropes. It follows immediately from (21)
that they satisfy two relations:
     i. Their sum is even,
     ii. None is larger than the sum of the other two;
and that these two conditions on p; q and r are sucient for the existence
of a; b and c. We conclude that our states are labelled by oriented trivalent
graphs, with integers pl associated to each links l, such that at every node
the relations i. and ii. are satis ed. By de nitions, these are Penrose's spin
networks [16]. Thus, a linear combination of trivalent loops with the same
support, in which every rope is fully antisymmetrized is uniquely determined
by an an imbedded, oriented, trivalent spin network. We shall denote these
fully antisymmetrized states as spin-network states. From the discussion we
have just had we can see that they comprise an independent basis.
    Using the above discussion as motivation, in the next section we provide
a complete de nition of spin networks and spin network quantum states.

3 Spin-network states in the loop representation
In this section we de ne the spin network states and their corresponding
di eomorphism invariant knot states. As de ned by Penrose, a spin network
is a trivalent graph, , in which the links l are labled by positive integers
pl , denoted \the color of the link", such that the sum of the colors of three
links adjacent to a node is even and none of them is larger than the sum of
the other two. To each spin network we may associate an orientation, +1
or 1, determined by assigning a cyclic ordering to the three lines emerging
from each node. In particular, an orientation is determined by a planar
representation of the graph (by the clockwise ordering of the lines), and
gets reversed by redrawing one of the intersection with two lines emerging
in inverted order. Here we consider imbedded, oriented, spin networks,
and we denote such objects by the capitalized latin letters S; T; R::: . An
imbedded spin network is a spin network plus an immersion of its graph
in the three-dimensional manifold . Later, in discussing the solution of
the di eomorphism constraint, we will consider equivalence classes of these
spin networks under di eomorphisms; these will be called \s-knots" and
indicated by lower case latin letters s; t; r; ::: .

                                     12
    Given a trivalent imbedded oriented spin network (from now on, just spin
network) S , we can construct a quantum state of the loop representation as
follows. First we replace every link l of the spin network by a rope of degree
p, where p is the color of the link l. Then, at every intersection we join the
segments that form the rope pairwise, in such a way that each segment is
joined with one of the segments of a di erent rope. As illustrated in the
previous section, the constraints on the coloring turn out to be precisely
the necessary and sucient conditions for the matching to be possible. The
matching producesQa (multiple) loop, which we denote as 1S . Then, we
consider the M = l pl ! loops mS ; m = 1; :::; M that can be obtained from
  S
 1 by permutations of the loops along each rope. (Each rope of color pl
produces pl ! terms.) We assign to each of these loops a sign factor ( 1)c(m)
which is positive/negative for even/odd permutations of the loops in 1S .
(Equivalently, one can identify c(m) with the number of crossings along
ropes, in a planar representation of the loops.) Finally we de ne the state
                              X
                       hS j  ( 1)c(m) ( 1)n(m) h mS j                    (22)
                              m
(here and in he following we write n( mS ) as n(m) for short; we recall that
n( ) is the number of single loops forming the multiple loop ). We denote
the state hS j de ned by equation (22) as spin network state, or the quantum
state associated with the spin network S .
     Notice that, up to the overall sign, the linear combinaton that de nes hS j
is independent on the particular rooting through the intersections chosen in
constructing 1S , because every other rooting is produced by the permuta-
tions. The overall sign is xed by the orientation of the spin network. For
concreteness, let us assign an orientation to the spin network by projecting
it on a plane, and assign ( 1)c(m) = 1 to the (unique) loop 1S among the
  S
  m that can be drawn without crossings the segments (c(1) = 0) along the
ropes and in the nodes. We will show in section 4 that the states hS j we
have de ned form a basis of independent states for the trivalent quantum
states.
     We represent spin network states simply by drawing their graphs and
labeling the edges with the corresponding colors, and, if necessary, with
the name of the loop or segment they correspond to. As an example, and
in order to illustrate how the signs are taken into account by the above



                                      13
de nitions, consider the spin network
                                           1                     β

                                               2        γ

                                           1                     α
                                                                     .
                                                                                                            (23)
This is expanded in loops as
                            1

                                2      =       -                          +
                            1

                                                                    (24)
because for the rst loop we have c = 0; n = 1 and for the second we have
c = 1; n = 1; therefore the spin network represents the state
    1               β

        2       γ                                  -1       -1
                        =              α∗γ∗β ∗γ                           -           α∗γ∗β∗γ    -1

                    α
    1
                                                                                                        .
                                                                                                            (25)
On the other hand, the spin network
                                           1       2         1
                                                                                                            (26)
is expanded in loops as
            1       2           1      =                                          +
                                                                  (27)
because we have c = 0; n = 2 for the rst loop and c = 1; n = 1 for the
second; therefore the spin network represents the state
                                           α1 * γ -1             α2 * γ       +       α1 * γ * α2 * γ
    1 α1 2 γ            1       α2 =
                                                                                                        .
                                                                                                            (28)
                                                       14
Notice the plus sign, contrary to the minus sign of the previous example.
     The construction above can be easilly extended to loops with intesections
of valence higher than 3. This is done by means of a simple generalization
of the spin networks, obtained by considering non-trivalent graphs colored
on the vertices al well as on the links. Or, equivalently, by trivalent spin
networks in which sets of nodes are located in the same spacial point. This
is worked out in detail in the Appendix.
     Now, since the spin network states hS j span the loop state space, it
follows that any ket state j i is uniquely determined by the values of the
hS j functionals on it. Namely, it is uniquely determined by the quantities
                                (S ) := hS j i:                          (29)
Furthermore, since, as we shall prove later, the bra states hS j are linearly
independent, any assignement of quantities (S ) corresponds to some ket
j i. Therefore, quantum states in the loop representation can be represented
by spin network functionals (S ). By doing so, we can forget the diculties
due to the Mandelstam identities, which the loop states ( ) must satisfy.
    In particular, we can consider spin networks characteristic states T (S ),
de ned by T (S ) = T;S . We will later see that the Ashtekar-Lewandowski
measure induces a scalar product in the loop representation under which the
spin network states are orthonormal; then we can identify the characteristic
states as the Hilbert duals of the spin network bra states. On the other
hand, this identi cation depends on the scalar product, and thus in general
one should not confuse the spin network characteristic states (kets) with the
spin network states (bras).
    It is easy to see that the calculations of the action of the Hamiltonian
constraint C , presented in [2] imply immediately that if (S ) vanishes on
all spin networks S which are not regular (formed by smooth and non self-
intersecting loops), then C (S ) = 0. Notice that this follows from the
combination of two results: the rst is that hS jC = 0 for all regular S ; the
second is that C (S ) = 0 if S is not regular; both these results are dis-
cussed in [2]. Thus, states (S ) with support on regular spin networks solve
the Hamiltonian constraint, and, at the same time, satisfy the Mandelstam
identities. Indeed, they are precisely the extensions of the loop states with
support on regular loops de ned implicitely in [2] and discussed in detail
in [26]. The spin network basis allows these solutions to be exhibited in a
much more direct form.
    The same conclusion may be reached using the form of the hamiltonian

                                     15
constraint described inR [7],pin which we consider the classically equivalent
form of the constraint  f C , where f are smooth functions on .
3.1 Di eomorphism invariance and spin networks in knot
    space
One of the main reasons of interest of the loop representation of quantum
gravity is the possibility of computing explicitely with di eomorphism in-
variant states. These are given by the knot states. A knot K is an equivalent
class of loops under di eomorphisms. We recall from [2] that a knots state,
which we denote as K , or simply as jK i in Dirac notation, is a state of
the quantum gravitational eld with support on all the loops that are in the
equivalence class K
                                      (
                                         = 1 if 2 K;
                    K ( ) = h jK i = = 0 otherwise:                      (30)

Clearly, the same idea works for the spin network states. Let us consider
the equivalent classes of embedded oriented spin networks under di eomor-
phisms. Such equivalence classes are entirely identi ed by the knotting
properties of the embedded graph forming the spin network and by its col-
oring. We call these equivalence classes knotted spin networks, or s-knots
for short, and indicate them with a lower case Latin letter as s; t; r::: . An
s-knot s can therefore be thought of as an abstract topological object inde-
pendent of a particular imbedding in space, in the same fashion as knots.
Then, for every knotted spin network s we can de ne a quantum state jsi
(a ket!) of the gravitational eld by
                                       (
                                         = 1 if S 2 s;
                      s (S ) = hS jsi = = 0 otherwise:                     (31)

    Notice that in general a knot state jK i does not satisfy the Mandelstam
relations. Di eomorphism invariant loop functionals representing physical
states should be constructed by suitable linear combination of the elemen-
tary knot states jK i. This must be done by nding suitable extensions of
the states from their values on regular knots to intersecting knots, using the
Mandelstam identities, as described in [26]. However, these constructions
are rather cumbersome, in spite of the fact that the rigorous results based
on the use of di eomorphism invariant measures on loop space [14] ensure
us of the existence of such states. The spin network construction provides
                                      16
a way to circumvent this diculty. Indeed, the s-knot state form a com-
plete set of solutions of the di eomorphism constraint; and the s-knot states
corresponding to regular spin networks are solutions of all the constraints
combined.
    The space of the trivalent s-knots is numerable, for the same reason for
which the set of the knots without intersections is numerable. However, we
recall that di eomorphism classes of graphs with intersections of order higher
than ve are continuous. To construct a separable basis for di eomorphism
invariant states including spin networks of all valences, a seperable basis
must be selected for functions on each of these moduli spaces. As these
spaces are nite dimensional, this can be accomplished. For a classi cation
of the resulting moduli spaces of higher intersections, see [32].
    This concludes the construction of the spin network states and of the
s-knot states in the loop representation. To set the stage for the demon-
stration of their independence, we rst de ne the spin network states in the
connection representation.

4 The connection representation
We recall that in the connection representation one may consider a loop state
  , or j i, de ned by the trace2 of the holonomy of the Ashtekar SL(2; C )
connection A along ,
                          (A) = hAj i = T [A; ] = Tr(U )                           (32)
Consider a spin network S . We can mimic the construction of the loop
representation, and de ne the quantum state
                                 X
                 S (A) = hAjS i = ( 1)c(m)+n(m) T [A; m
                                                      S ];       (33)
                                        m
where, we recall, n is the number of single loops and c counts the terms
of the symmetrization. Let us analyse this state in some detail. For every
every link l with color pl , there are p parallel propagators Ul (A) along the
link l, each one in the spin 1=2 representation, that enter the de nition
   2 Note that here we do not use the factor of 1=2 that has been conventional since the
work of Ashtekar and Isham [13], but return to the original convention of ref. [2]. This
choice is substantally more convenient for the present formalism, because otherwise we
have to keep track of a factor of 1=2 for every trace, and these factors come into the
relations between the spin networks and the loop states.

                                            17
of S (A). Let us indicate tensors' indices explicitely; we introduce spinor
indices A; B; ::: with value 0; 1. The connection A has components AA B ,
which form an sl(2; C ) matrix, and its parallel propagator along a link l is a
matrix Ul AB in the SL(2; C ) group. Since SL(2; C ) is the group of matrices
with unit determinant, we have
                      det Ul = 12 AB CD Ul CA Ul DB = 1;                (34)
where AB is the totally antisimmetric two dimensional object de ned by,
                                  01 = 01 = 1:                          (35)
One can write S (A) explicitely in terms of the parallel propagarors Ul AB ,
the objects AB and AB and the Kroeneker delta AB . Thus, any spin network
state can be expressed by means of a certain tensor expression formed by
sl(2; C ) tensors,  and  objects.
    Penrose has described in [33] a graphical notation for tensor expressions
of this kind. This notation is going to play a role in what follows, so we
begin by recalling its main ingredients. We indicate two-indices tensors
with thick lines, with the indices at the open ends of the line, respecting
the distinction between upper indices, indicated by lines pointing up and
lower indices, corresponding to lines pointing down. The sum over repeated
indices is indicated by tying two lines together. More precisely, we indicate
the matrix of the parallel propagator U BA of an (open or closed) curve as
a vertical bold line as in
                                                B

                                   B
                            Uα A                    α

                                                A       ,
                                                                    (36)
where the label is understood unless needed for clarity; we indicate the
antisymmetric tensors as in
                                            A   B
                              ε
                                  AB




                              ε AB          A   B   ,
                                                                          (37)

                                       18
and the Kroneker delta as in
                                                           A

                                     δB
                                         A


                                                           B   .
                                                                      (38)
Finally, we indicate the sum over repeated indices by connecting the open
ends of the lines where the indices are. We then have, for instance,

                            Tr                   =
                                                           β
                                          α β
                                                 =         α




                                          α -1   = -               α


                                                                   B
                                          B
                                                 = -
                                     A
                                                                   A       .
                                                                                     (39)
Also
                                              = -
                            A    B                     A               B


                                                       B
                                 A

                                 B
                                             =         A




                            α        α
                                             =
                                                                           .
                                                                                     (40)
The most interesting relation is the identity
                        AB CD AD CB = BD AC ;                                  (41)
which becomes

                        -                         -                            = 0

                                                                          (42)
which is of course related to the loop representation spinor identity. Because
of this last relation, in the Penrose diagram of any loop state we can use the

                                                 19
graphical relation
                     =       1/2       +    1/2

                                                                          (43)
where the bar indicates simmetrization, on any (true) intersection, or over-
lapping loop.
    Now, consider a generic (multiple) loop state in the connection repre-
sentation; this is given as a product of terms, each of which is the trace
of a product of matrices. We can represent these traces in terms of the
corresponding graphical tensor diagram, which will result as a set of closed
lines. We adopt the additional convention of drawing lines that form a rope
as nearby parallel lines, and of reproducing the intersections of the original
loops as intersections in the Penrose diagram (true intersections, represent-
ing intersections of the loop states, should be distinguished from accidental
intersection forced by the planar nature of the Penrose diagram). In this
way every multiple loop state is represented as a closed diagram. Let us
denote this diagram as G( ) (for Graphical Tensor notation).
    Notice that the diagram G( ) reproduces the topological features of
the original loop ; it can be naively thought as a simple two-dimensional
drawing of the loop itself. But, the correspondence is not immediate, as is
clear from the fact that the sign relations above imply that the same loop
may correspond to either G( ) or to G( ) depending on the way the loop
is drawn.

                         α         ;   α                   -   α


                                                                         (44)
   In order to distinguish between the drawing of the loop and the graphical
tensor notation G( ) of the trace of the corresponding holonomy, from now
on we denote the drawing of the loop as D( ). G( ) cannot be immediately
identi ed with D( ). However, the relation between the graphical tensor
diagram G( ) of the tensor (A) and the planar representation D( ) of
the loop is not too dicult to work out. In fact, we have
                      G( ) = ( 1)m( )+c( )+n( ) D( )                     (45)
where m( ) is the number of minima in the diagram D( ), c( ) is the num-
ber of crossings and n( ) is, as before, the number of single loop components
                                       20
of . This is an important formula, since it allows one to translate rigor-
ously between graphical relations of the loop pictures and tensor relations of
the corresponding holonomies. In a sense, this formula renders explicit an
intuition that underlies the entire construction of the loop representation.
    Let us work out the main consequence of this formula in the spin net-
work context. The de nition of the spin network states becomes, in tensor
graphical notation
                           X
                   G(s) = ( 1)c(m) ( 1)n(m)+1 G( ms ):                   (46)
                            m
Therefore, expressing the right hand side in D notation, we have
             X
     G(s) = ( 1)c(m)+1 ( 1)n(m)+1 ( 1)m(m)+c(m)+n(m) D( ms )             (47)
               m
or, simplifying the even exponents, noticing that the number of minima
does not depend on the permutations, and absorbing an overall sign in the
orientation                        X
                           G(s) = D( ms ):                           (48)
                                      m
Thus we obtain the crucial conclusion that the tensor representing the spin
network is obtained by writing one of the loop states, and consider all the
permutations with no sign factor, namely by considering all symmetrizations
of the lines along each rope. The resulting linear combination of graphical
tensors gives directly the tensor representing the spin network state (up
to an overall sign, that we can absorb in the orientation). Thus, we can
conclude that the antisymmetrization that de nes the spin network states
is in fact a symmetrization of the SL(2,C) tensor indices. Let us now study
what such a symmetrization implies
    For every SL(2,C) tensor, we have from (34) the well known relation
                          AB CD UCA = (U 1 )DB :                      (49)
Consider a link l, and let UAB be the paralell propagator of A along l.
Consider the product of two such propagators along the same link
                             UACBD  UAB UCD                     (50)
This can be written as the sum of its symmetrized and antisymmetrized
components
                    UACBD = 21 UAC(BD) + 21 UAC[BD]              (51)

                                     21
However, it is straightforward to show from the properties of two component
spinors that
                                UAC[BD] = AC BD :                          (52)
so that we have the identity
                         UAB UCD = 12 UA(B UCD) + 12 AC BD                 (53)
If we write this in graphical tensor notation we have precisely equation (13).
Following the same procedure, it is easy to show that a product of matrices
UBA1 1 UBA2 2 :::UBAnn can be decomposed in a sum of terms, each one formed
by totally symmetrized terms UB(1A1 UBA2 2 :::UBAk k ) times a product of epsilon
matrices.
    Of course what is going on here has a direct interpretation in terms
of SU (2) representation theory. Each matrix UAB lives in the spin 1=2
representation of SU (2); the product of n of these matrices lives in the n-th
tensor power of the spin 1=2 representation, and this tensor product can
be decomposed in the sum of irreducible representations. The irreducible
representations are simply obtained by symmetrizing on the spin 1/2 indices.
The reason we have reconstructed the details of the decomposition, is that
this leads us to the precise relation between the tensorial expression of the
connection representation states and the loop representation notation.
    In fact, a fully antisymmetrized rope of degree p is represented in matrix
notation by a fully symmetrized tensor product of p parallel propagators
in the fundamental spin 1=2 representation. Therefore a rope of degree p
corresponds in the connection representation to a propagator in the spin
p=2 representation. The result that every loop can be uniquely expanded
in the spin network basis is equivalent to statements that the symmetrized
products of the fundamental representation of SL(2; C ) gives all irreducible
representations.
4.1 Nodes and 3j symbols: Explicit relations
The trivalent intersections between three ropes de ne an SL(2; C ) invariant
product of three irreducible representations. Clearly the fact that there is a
unique trivalent intersection in the loop representation is the re ection of the
fact that there is a unique way of combining three irreducible representations
to get the singlet representation, or, equivalently, that there is a unique
decomposition of the tensor product of two irreducible representations. In

                                       22
this subsection we make the relation between the two formalisms explicit,
for the sake of completeness.
    Consider a triple intersection with adjacent lines colored p; q and r.
These correspond to the representations with angular momenta lp = p=2,
lq = q=2 and lr = r=2. The restriction on p; q and r that p + q + r is even
and none is larger than the sum of the other two corresponds to the basic
tensor algebra relations of the algebra of the irreducible representations of
SL(2; C ), namely the angular momentum addition rules. In fact, the two
conditions are equivalent to the following familiar condition on lr once lp
and lq are xed:
                 lr = jlp lq j; jlp lq j + 1; ::::; (lp + lq ) 1; lp + lq :        (54)
Now, let p; q, and r be xed, and let us study the corresponding intersection
in the connection representation. This is given by a summation over the
symmetrized indices of the three products of parallel propagators. Let us
raise all the indices of the propagators adjacent to the node. Let us denote
by UBA the spin 1=2 propagator along the link colored p, and by VBA and
WBA the propagators along the links colored q and r, where the propagators
are oriented towards he intersection, so that the upstairs indices refer to the
end on the intersection. Since the other index of each matrix is not going to
play any role, we drop it, and write simply U A V A and W A. We must have
at the intersection
               U A1 :::U Ap V B1 :::V Bq W C1 :::W Cr KA1 :::Ap;B1 :::Bq ;C1 :::Cr (55)
where KA1 :::Ap;B1 :::Bq ;C1 :::Cr is an invariant tensor, symmetric in the rst p
entries, the middle q and the last r. Since the only invariant tensor is AB ,
KA1 :::Ap;B1 :::Bq ;C1 :::Cr must be a sum of products of AB 's. None of the AB 's
can have both indices among the rst p indices of KA1 :::Ap;B1 :::Bq ;C1 :::Cr , since
AB is antisymmetric and the rst p indices are symmetrised. Similarly for
the middle q and the last r. Thus we have AB 's with an A index and a
B index (let's say we have a of them) AB 's with a B index and a C index
(b of them) AB 's with a C index and an A index (c of them). Clearly we
must have a + b = p; b + c = q and c + a + r. Thus KA1 :::Ap;B1 :::Bq ;C1 :::Cr may
contain a term of the form
                  Ac+1 B1 :::ApBa Ba+1 C1 :::Bq Cb Cb+1 A1 :::Br Ac          (56)
We have to symmetrize this in each of the three set of indices. We obtain
p!q!r! terms, and it is not dicult to see that this sum is the only invariant
                                          23
tensor with the required properties. Thus
                                X
  KA1 :::Ap;B1 :::Bq ;C1 :::Cr = Ac+1 B1 :::ApBa Ba+1C1 :::Bq Cb Cb+1 A1 :::Br Ac
                                                                                     (57)
where the sum is over all the symmetrizations of the A; B and C indices.
Now, notice that, if we read the graphical representation of the tensor as
representing the loops, each of the terms in the sum corresponds precisely
to the rooting of a individual loops between the p and the q links, and so
on. Thus, we obtain precisely the spin network vertex. On other hand, the
relation between the matrix KA1 :::Ap;B1 :::Bq ;C1 :::Cr and the 3j symbols is also
clear. For every representation with spin lp, let us introduce the index mp
that takes the (2lp + 1) values mp = lp ; :::; lp . And in the basis vmp in the
representation space related to the fully symmetrized tensor product of 2lp
spinors A1 ::: Ap , we write
                              vmp = (A1 ::: Ap ) mA1p:::Ap                            (58)
Then we can write the vertex in this basis as
           Kmp mq mr = mA1p:::Ap mB1q:::Bq mC1r:::Cr KA1 :::Ap;B1 :::Bq ;C1 :::Cr   (59)
By uniqueness this must be proportional to the 3j symbols of SU(2):
                                                  !
                         Kmp mq mr            lp lq lr
                                               mp mq mr :                              (60)

5 Demonstration of the independence of the spin
  network basis
We are nally in the position to prove the independence of the spin network
states jsi. We will do this in the connection representation. The indepen-
dence of these states is a linear property, and it should therefore be possible
to prove it using only the linear structure of the space. However, it is much
easier to construct a proof using an (arbitrary) inner product structure on
the state space. Since linear independence is a linear property, once we have
proven independence using a speci c inner product, the result is independent
from the inner product used.
    Ashtekar and Lewandowski [14] have recently studied calculus on the
space of connections, and have de ned a measure dAL (A) on (a suitable

                                              24
extension of) the space of connections, or, equivalently, a generalized mea-
sure on the space of connections [28]. Loop states, and their products are all
measurable in this measure (in fact, the measure is de ned using the tech-
nology of cylindrical measures, where the cylindrical functions are precisely
the loop states.) Thus, the measure de nes a quadratic form, or a scalar
product, on the linear span of the loop states, which is nite as long as
we consider only nite linear combination. For our purposes, the measure
dAL (A) is convenient for several reasons. First because it is di eomor-
phism invariant. Second, because it is under good control, so calculations
with it are easy. Here, we will use the original Ashtekar Lewandowski mea-
sure de ned for SU (2) connections. The extension to SL(2; C ) connections,
is discussed in refs. [15]. In the present context, since loop states, as func-
tionals on SL(2; C ) connections are holomorphic (functions of A and not A)
they are determined by their restriction on the SU (2) connections; thus, the
SU (2) measure that we employ de nes an Hilbert space structure on these
functionals, and this is all we need here. In any case, we refer the reader to
reference refs. [15] for a much more accurate treatement of this point.
    Let us thus consider functionals f (A) of the connection of the form
                            f (A) = f (U 1 (A); :::; U n (A));             (61)
where f (g1 ; :::; gn ) is a function on the n th power of SL(2; C ), and thus,
in particular on the n th power of SU (2). An example is provided by the
loop states (A). The AL measure can be characterised as follows by
                  Z                     Z
                     dAL (A)f (A) = f (g1 ; :::; gn ) dH (g1 ; :::; gn )  (62)
where dH is the Haar measure on the n-th power of SU (2). The measure
de nes an inner product between loop states via
                             Z
                  ( ; ) = dAL (A)  (A) (A):                    (63)
    Now, what we want to prove is that the spin network states s are
linearly independent. Suppose that we can prove that they are all orthogonal
with respect to this scalar product, namely
                                 ( s ; s ) 6= 0                           (64)
for every s, and
                      ( s ; s0 ) = 0    for every s0 6= s:                (65)
                                       25
Then their linear independence follows, because if there were a linear com-
bination of spin network states such that
                                   X
                                s=     cm sm                            (66)
                                    m
we would have, taking the scalar product of the above equation with s
itself, a vanishing right hand side and a non-vanishing left hand side. Thus,
to prove independence, we have to prove (64) and (65).
    Let us consider a given spin network s. We have, using de nitions
                                  Z
                       ( s ; s ) = dAL (A) s (A) s (A):                (67)
The spin network state is a sum (over permutations m) of products (over
the single loops in the multiple loop ms ) of traces of products (over the
              j covered by the loop
single links lim                     im ) of holonomies of Aa . Then
                         X                Y Y
                     s = ( 1)n(m)+c(m) Tr Ulim       j                (68)
                          m                 i        j
Therefore, using the de nition of the Ashtekar-Lewandowski measure, we
have
                     Z                X
         ( s ; s0 ) = dH (g(1):::g(L)) ( 1)n(m)+c(m)
           Y Y j X n(m0 )+mc(m0 ) Y Y j 0
          Tr g(lim ) ( 1)                     Tr g(li0 m0 )      (69)
            i      j          m0                i0       j0
where we have labelled as 1::::L the links of the spin network. Now we have
to use properties of the SU (2) Haar measure. The main properties we need
are
                                  Z
                                     dH (g) = 1
                          Z
                            dH (g) U (g)AB = 0
                  Z
                     dH (g) U (g)AB U (g)CD = 12 AC BD               (70)
See reference [35] for a detailed discussion.
   Let us analyze the e ect of the integration graphically.
                                                R           Pick a link l,
and consider the corresponding group integration dH (g(l)). Let the colors
                                     26
of this link be p and p0 for s and s0 . Then the integration over g(l) is the
integration over the product of 2p U 's. The result is the product of AB 's
described above. Notice, however, that only the terms in which all the AB 's
have one index coming from one of the spin networks and one index from
the other can survive, because the others vanish due to the symmetry in the
spin network indices and the antisymmetry in the result of the integration.
Therefore, in each of the links involved in the integration there should be
precisely the same number of segments in s and s0. This is sucient to see
that any two spin network states corresponding to di erent spin networks
are orthogonal.
    Let us now take s = s0 . Then, integrating the link l gives a set of
epsilons that connects the two copies of s one with the other. We obtain
thus terms in which, at every end of l the two other adjacent links can simply
be retraced back, plus terms which will vanish upon the next integration.
Thus the two copies of s get completely retraced back, leaving, at the end
just products of integrations over the identity, each giving 1. Thus, we have
shown that all spin network states are normalized. This completes the proof
for trivalent states. The extension to higher valence intersections is simple;
see also [28]. We may note that this result parallels the discussion of the
independence of the spin network basis for hamiltonian lattice gauge theory,
given, for example, in Furmanski and Kowala [19]. Given that the Ashtekar-
Lewandowski measure is built from the projective limit of inner products for
lattice gauge theories, for all analytic embeddings of lattices in , it is not
surprising that the result extends from lattice gauge theory to this case.

6 Relationship between the connection and the
  loop representation
In this section we review the relation between the loop representation Rl
and the connection representation Rc , which was introduced in [2]. This
relation is simpler in the light of the spin network basis. To see this, we may
recall from [2] that there exists a third relevant representation. This is the
representation R c dual to the connection representation. The (ket) states in
R c are, by de nition, the bra-states of the connection representation, namely
they are linear functionals on the space of functionals (A). Equivalently,
we may think of these states as measures on the space of the connections.
We denote the states in Rc by jdi. The operators de ning in Rc are
immediately de ned also in Rc, by their dual action.

                                      27
    In the absence of an inner product there is no canonical map between the
state space of R c and the state space of Rc . On the other hand, however, the
representation R c is directly related to the loop representation Rl . In fact,
by double duality, any functional of the connection (A) de nes a linear
map on the state space of R c , via
                                           Z
                       h jdi = hdj i = d(A) (A):                        (71)
In particular, each loop state j i, which is de ned in the connection rep-
resentation Rc by hAj i = T [A; ], determines a dual state h j in Rc ,
via                                     Z
                   h jdi = hdj i = d(A) T [A; ]                    (72)
By de nition of the loop representation [2], these bra states h j in Rc are
to be identi ed precisely with the loop states h j:
                                  h j = h j;                               (73)
In other words, the loop representation state ( ) is the state that is repre-
sented in the dual connection representation Rc by the measure d, where
                                  Z
                           ( ) = d(A)T [A; ]:                           (74)
    This construction depends only on the linear structure of the quantum
theory, namely it does not depend on a speci c scalar product ( ; ) which may
or may not be de ned on the state space. In the absence of a scalar product
there is no canonical map between ket-space and bra-space, and therefore no
canonical association of a dual state (a measure) d(A) to a given connection
representation state (A); nor, equivalently, there is any canonical mapping
between the connection representation Rc and loop representation Rl .
    If a scalar product is given, then we can map connection representation
states into loop representation states, because, given a connection represen-
tation functional (A), there is a unique dual state d (A) such that, for
every y0 ,
                               hd j 0 i = ( ; 0 )                        (75)
And the loop state ( ) corresponding to the connection representation
state (A) is then given by
                                ( ) = h jd i:                             (76)
                                      28
In particular, a scalar product in the connection representation can be as-
signed by xing a measure d(A) on the space of connections, so that
                                 Z
                            0
                        ( ; ) = d(A) (A) 0 (A):                       (77)
Then, the induced map between the connection representation and the loop
representation is the known expression for the loop transform
                             Z
                        ( ) = d(A) T (A; ) 0 (A):                  (78)
To implement this relation explicitely we must use a measure d(A) which
respects the invariances of the theory. Non-trivial gauge-invariant and di eo-
morphism-invariant (generalised) measures on the space of connection have
recently being constructed[14], and the Ashtekar-Lewandowski measure we
used above is the simplest of these. The existence of this measure allows
us to establish a de nite linear map between the connection and the loop
representation. Let us do so, and study its consequences. We will discuss
later the extent to which we can take the resulting scalar product, and thus
the resulting identi cation of the two representations, as the \physically
correct" one.
    For every ket state (A) in the connection representation, the Ashtekar-
Lewandowski scalar product associates to it the bra state (or measure)
d (A) = dAL(A) (A). Let us consider a spin network state s(A). The
corresponding bra state state is ds (A) = dAL (A) s (A). By the property
of the spin network states under the Ashtekar-Lewandowski integration, we
have then the remarkable result
                        ( s ; s0 ) = hds j s0 i = ss0 :                (79)
The loop representation state bra state hsj corresponding to s is de ned
solely in terms of the linear properties of the representation. The loop
representation ket state jsi, on the other hand, is de ned by
                                   Z
                           s ( ) =   ds(A)T [A; ]:                  (80)
and it follows immediately that it is the adjoint of hsj. Thus, the Ashtekar
Lewandowski inner product becomes, in the loop representation:
                                 hsjs0i = ss0 ;                         (81)
                                       29
a remarkable result indeed. In other words the spin network basis is orthog-
onal with respect to this inner product. It is important to notice that these
results do not hold for the loop states themselves, for which inner products
of the form h j 0 i =  0 are inconsistent with the Mandelstam relations.
    Finally, let us note that the condition on the theory's physical inner prod-
uct is that it makes the real observables hermitian. While little is known
about the solution of this condition, because of the absence of explicit opera-
tor expressions for physical observables, we may say more at the kinematical
and spatially di eomorphism invariant level. At the kinematical level, we
may note that the volume and area operators are enough to distinguish all
spin networks from each other. This means that they must be orthogonal
to each other in any kinematical inner product. If we impose the additional
conditions that the loop operators T [ ] be hermitian, which means that we
are describing Euclidean quantum gravityor a formulation such as that in
[34] in which the connection is real, then it is straightforward to show that,
at this kinematical level, the spin network states have unit norms. An im-
portant open problem is whether there is a di erent choice of norms for the
spin network basis that realizes the Minkowskian reality conditions.
    At the di eomorphism invariant level, we may note that we have at least
one explicit observable, which is the volume of the spatial slice . If this is
to be hermitian then we know that the spin network states corresponding
to di erent volumes must be orthogonal to each other. This is related to
the fact that both the area and volume [10] are indeed symmetric with
respect to the Ashtekar-Lewandowski inner product. We may note that
the di eomorphism invariant inner product is physically meaningful in the
treatment of evolution described in [7, 11]

7 Penrose diagram notation
Our nal task in this paper is to exploit the results we have described to in-
troduce a notation for the loop states, which simpli es the graphical calculus
in the loop representation. We recall that we indicate as D( ) the pictorial
representation of the loop . We are now going to de ne a notation for the
loop states, which we denote as the Penrose notation, or P notation. (This
was also called the binor formalism by Penrose.) This is done as follows. In
P notation a loop state j i is also represented by a certain pictorial represen-
tation of the loop itself, which, to distinguish it, we will call P ( ). However,
the representation takes into account the sign factor that we discussed in

                                       30
previous sections. Thus, we choose the convention that the diagram of a
loop, P ( ) in P notation is related to the loop state j i by ( 1)n( )+1 j i,
where n( ), we recall, indicates the number of single loops, or components,
of the multiple loop . In other words, the P notation P ( ) of a loop state
j i is de ned by
                          P ( ) = ( 1)n(a)+1 D( ):                      (82)
The important aspect of the P notation is that with these conventions the
the spinor identy is now local. In fact it now reads as


                        +                  +               = 0
                                                             .
                                                                           (83)
     Therefore equation (13) holds rigorously whithin this notation. Thus can
solve the spinor identity (on trivalent states) by restricting to the states in
which every rope is (in P notation) fully antisymmetrized. It is important
to note that the P notation is completely topological, in that a diagram
corresponds to the same loop state no matter how it is oriented ot drawn.
This is a great advantage in calculations.
     For completeness we mention a variant of the P notation, has been used
in some published work [10]. The variant, which we may denote Symmetric
Penrose notation, corresponds to what Penrose called the spinor calculus,
as opposed to binor calculus. In this notation, which we will refer to as SP
notation, the diagram that corresponds to a loop will be labled S ( ). It
is de ned by,
                     S ( ) = ( 1)n( )+c( )+m( )+1 D( ):                    (84)
We recall that c( ) and m( ) are the number of crossings and the number
of minima in D( ). Notice that the SP notation is not "topological", in the
sense that the way the loop a is drawn matters for the determination of the
sign: adding a minumun and a maximum is equiavelent to change the sign
of the state. Notice that the permutations of the loops along a rope change
the number of crossings therefore the antisimmetrization in the P notation
corresponds to a symmetrization in SP notation (hence the name). While
it is more cumbersome for calculation, the signi cance of the SP notation is
that it has an immediate interpretation in terms of Penrose graphical tensor
calculus, which we de ned earlier in the connection representation. Indeed,


                                      31
we have immediately that
                              SP ( ) = G( ):                          (85)
    Finally, we mention the fact that the P notationcan be obtained from
the graphical tensor notation by adding the immaginary unit to each , and
adding a minus one for every crossing.
7.1 Loop operators in Penrose notation
A most valuable aspect of the Penrose diagram notation we have introduced
is the simpli cation it allows in the calculus with the loop operators. In
this section we describe the action of the loop operators on the loop states
expressed in Penrose notation.
    We recall [2] that in terms of the standard loop notation the action of
the loop operators T 1 and T 2 is given by
          h jT a [ ](s) = a[ ; (s)](h  j h X 1 j)                    (86)
            ab               a          b               r  i
       h jT [ ](s; t) =  [ ; (s)] [ ; (t)] ( 1) h( st )i j (87)
                                                          (  )
                                                     i
The distributional factor a [ ; (s)] (which doesn't play any role in the
diagramatics) is de ned in [2]. The geometrical part of the action of these
operators can be coded in the \grasping" action shown in

                                    2
                                   lp
                                             a
                                                 (       -        )
           α        β
                                                                          (88)
However, as is well known by anybody who attempted to perform complex
computations with these operators, the local graphical action expressed in
eq. (88) does not suce to compute the correct linear combination appearing
in the r.h.s of eq. (87). The diculty is given by the signs in front of the
various terms. These signs are dictated by the global rooting properties of
the loop that are being grasped. In particular the sign is determined in
(87) by r(i), which is de ned [2] as the number of segments that have to
be reversed in order to obtain a consistent orientation of the loop after the
rerooting. While complete, this way of determining the sign is cumbersome,
and in computing the action of operators as the area, the Hamiltonian, or the
volume, the determination of the signs is the hardest part of the calculation.
This diculty disappears using the Penrose diagram notation.
                                        32
   Let us begin by considering the action of T 1 on a loop state.

                      T [α] (s )
                              a
                                                              β
                                                                  .
                                                                      (89)
To compute this we express the r.h.s of in Penrose notation. The result is
                                              β               β
               l 2p
                      a
                                  (                +                  )
                                              α               α
                                                                              .
                                                                                      (90)
Notice the plus sign, due to the change of sign
                              β                          -1
                                  =                α∗β
                              α
                                                                  .
                                                                                      (91)
This suggests that we indicate the operator T a [ ](s) by
                                                                      a
                          a
                 T [β] (s )                                               β

                                                                    (92)
To notate the action of the operator we may then introduce the following
fundamental \grasping" rule


                                          2        a
                              =       l   p
                      a
                                                                                  .
                                                                                      (93)



                                              33
By using this rule we have immediately the correct action, represented as

                      β                            e   β
                                         2
                      a       =      l   p
                                                       α
                          α
                                                           .
                                                                       (94)
   The good news are that this generalizes immediately to the higher order
loop operators. For example, let us represent the T 2 loop operator as

                                              T [α] (s s )
             e        b
                                               eb
                                                               1   2

                                                                       .
                                                                     (95)
Then we can use the fundamental grasping rule above to compute the action
of T 2 on a generic state. We obtain


                                          e    b
                              =   l p4
                 e    b


                                                                   .
                                                                         (96)
By expanding the diagrams, and taking into account the sign rules, it is
straightforward to show that the r.h.s of this diagram represents the correct
linear combination of loop states, corresponding to the r.h.s of equation
(87). This result generalizes to higher order T n operators. Thus, by using
the Penrose notation the grasping rule of eq. (93) encodes automatically the
pattern of the signs in the action of the T n operators.
    These simpli cations extend to all the higher T n operators. For example,
in [10] we showed how this this notation simpli es the computation of the
action of the volume operator which is de ned in terms of a T 3 operator.
This made much simpler the work of solving the corresponding spectral
problem, leading to the computation of the eigenstates and eigenvalues of
the operator that corresponds to the volume of an arbitrary region of space.
                                         34
8 Conclusion
We have de ned a basis of independent states in the loop and in the connec-
tion representations of quantum gravity which solves the Mandelstam iden-
tities. This basis is labelled by a generalization of Penrose spin networks. It
is orthonormal in the scalar product de ned by the Asktekar-Lewandowski
measure, and provides a simple relation between the connection and the
loop representation. We have introduced a notation for the loop states of
quantum gravity based on Penrose's graphical tensor notation. In this no-
tation, the action of the loop operators becomes local, and can be expressed
in terms of the simple graphical rule given in equation (93).
    An intriguing suggestion on the possibility of modifying the framework
we have presented in this paper follows from the following observation. Be-
cause of the short-scale discretness of the geometry [10], the only remain-
ing divergences in nonperturbative quantum gravity must be infrared diver-
gences, analogous to the spikes, or the uncontrolled proliferation of \baby
universes" seen in nonperturbative numerical calculations employing dy-
namical triangulations [36] in both two and four dimensions. In the present
context, a source of such divergences may be the sum over the colorings
of the spin networks, which label the representations of SU (2). This sug-
gests that a natural invariant regularization of the theory could be provided
by replacing SU (2) with the quantum group SL(2)q . Such a strategy has
been successfully implemented in 3 dimensions by Turaev and Viro [21],
and there have been attempts to extend it to four dimensional di eomor-
phism invariant theories [23]. The use of q-deformed spin networks in the
loop representation of quantum gravity is presently under investigation [37].
Furthermore, spin networks may make it possible to de ne quantum gravity
on manifolds with a nite boundary [38], and to use the methods of topolog-
ical eld theory to describe the structure of the physical quantum gravity
state space in the presence of boundaries. In this context, the level q of
SL(2)q turns out to be related to the inverse of the cosmological constant
[38]. These investigations reinforce the conjecture that the q deformation
could play the role of infrared regulator. The possible relevance of q defor-
mations of the gauge group SU (2)L in quantum gravity is also suggested by
the important role quantum groups play in knot theory [39], as well as by
the possibility of quantum-gravity induced, quantum-group deformations of
the space-symmetries [40].
    Finally, we remark that the existence of a spin network basis for the
space of di eomorphism invariant states of the quantum gravitational eld,

                                      35
as well as the important role they seem to play in both practical calculations
[10, 11, 12, 38] and mathematical developments [28, 15, 27] may be seen as
vindicating the picture of a discrete, combinatorial description of spacetime
geometry, as well as the reasoning that led Roger Penrose to their original
construction [16].

Acknowledgements
We thank Roger Penrose for introducing us to the details of the spin network
calculus and John Baez and Louis Kau man for explanations and various
suggestions about the use of spin networks. We also thank Roumen Borissov
for many comments and suggestions, Abhay Ashtekar, Bernd Bruegmann,
Louis Crane, Junichi Iwasaki, Renata Loll, Seth Major, Jorge Pullin and
other members of the Center for Gravitational Physics and Geometry for
discussions as well as for comments on an earlier draft of this paper. We
are grateful to Harlow Igims for help with the gures. Finally, ls would
like to thank Prof. Chris Isham and the Newton institute for support for
a visit during which this work was begun, and Prof. Mauro Carfora and
SISSA for support and hospitality, where it was continued. This work was
partially supported by the NSF under grants PHY539634, PHY9016733,
PHY9311465 and INT8815209 and by research funds of Penn State Univer-
sity.

Appendix
In this Appendix we extend the de nition of spin network states to inter-
sections of any order. The complication introduced by higher order inter-
sections is the fact that the order of the ropes entering the intersection does
not determine the routing uniquely. For instance, in the simplest possi-
ble fourth order intersection, with all four ropes of order 1, we have three
possible rootings




                                                                          (97)

                                      36
out of which two are independent, due to the spinor identity. Neverthe-
less, with a small amount of additional technical machinery, it is possible
to extend the spin network basis to include arbitrary intersections. This
is because given the order n of an intersection i, and given the coloring
p1 ; :::; pn of the n ropes adjacent to i, there is only a nite number of ways
of rootings the loops through the intersection, and therefore a (smaller) -
nite number k(p1 ; :::; pn ) of independent rootings. For completeness, we put
k(p1 ; :::; pn ) = 0 if a consistent rooting through the intersection doesPnot
exist for n ropes of orders p1 ; :::; pn ; this is for instance the case if j pj
is odd. In the particular case of trivalent intersections (n = 3) we have
k(p1 ; :::; p3 ) = 1 if the sum of three colors pj is even and none of the three
is larger than the sum of the other two, and k(p1 ; :::; p3 ) = 0 otherwise.
      In order to extend the de nition of spin network states to non-trivalent
loops, it is sucient to choose a unique way of labeling the k(p1 ; :::; pn )
independent rootings through an intersection i, by means of an integer vi =
1; :::; k(p1 ; :::; pn ). Once this is done, we de ne a generalized spin network s
as an oriented imbedded graph , with positive integers, or colors, pl and
vi assigned to each link l and to each of node i; satisfying the relations
vi  k(p1; :::; pn ), p1 ; :::; pn being the colors of the links adjacent to the node
i. The construction of the corresponding spin network quantum states hsj
is then as before.
      The task of labeling independent spin networks can be achieved as fol-
lows. For every n, we choose a unique trivalent graph (n) with n free ends,
and no closed loop; for instance, we may choose




                                                                                  (98)
Such a graph will have n links adjacent to the free ends, and (n 3) internal
links, which we denote as \virtual" links. For every n, and every set of colors
p1 ; :::; pn we consider the possible colorings q1 ; :::; q(n 3) of the virtual links
of (n) which are compatible with the colorings p1 ; :::; pn of its external links
(under the spin networks vertex conditions). We obtain in this way a family
of colored trivalent spin networks (1n) ; :::; (kn(p) 1 ;:::;pn) with n external links
colored p1 ; :::; pn . It is not dicult to see that these are linear combinations
of rootings through the intersection which exhaust all possibilities, up to the

                                         37
spinor identities and which are indipendent from each other. We label these
intersection with the integer v1 = 1; :::; k(p1 ; :::; pn ). If there is no way of
matching the coloring we put k(p1 ; :::; pn ) = 0.
    Let us work out an example of fourth order intersection.




                                                   .
                                                                        (99)
We arbitrarily pair the four ropes; for instance, let us pair the North and
West ropes and the South and East ones, and \expand" the intersection by
introducing an additional (\virtual") rope between the joins of the paired
ropes: We obtain




                                                       .
                                                                      (100)
In this way, the fourth order intersection is \expanded" into two trivalent
intersections. Notice that in Figure 12 the external ropes are symmetrized,
while the internal one is not. By using the spinor relations, we can then
replace the diagram with a linear combination of diagrams in which the
internal rope too is symmetrized. Thus, we can represent the intersection




                                       38
as
                   p                                 p



                              =             ci   q       i
         q               s         i
                                                                 s
                   r                                         r       .
                                                                       (101)
where we have used the spin network notation. The coecients ci depend
on (and can be computed from) the original rootings in the fourth order
intersection. The index i ranges from max(jp qj; jr sj) to min(p + q; r + s).
Finally, once the pairing is chosen, it is clear that the decomposition of
eq. (13) is always possible and unique, and it reduces the spinor identities
completely. Thus, we have
             k(p; q; r; s) = max(jp qj; jr sj) min(p + q; r + s)         (102)
independent fourth order intersections between ropes of orders (p; q; r; s),
and we have a simple way of ordering them in terms of the color of the
internal rope.

References
 [1] R Gambini A Trias: Phys Rev D23 (1981) 553; Lett al Nuovo Cimento
     38 (1983) 497; Phys Rev Lett 53 (1984) 2359; Nucl Phys B278 (1986)
     436; R Gambini L Leal A Trias: Phys Rev D39 (1989) 3127; R Gambini:
     Phys Lett B 255 (1991) 180
 [2] C Rovelli L Smolin: Nucl Phys B133 (1990) 80
 [3] B Brugmann: Phys Rev D 43 (1991) 566
 [4] C Rovelli L Smolin: Phys Rev Lett 61 (1988) 1155
 [5] J Baez: Knots and Quantum Gravity, Oxford Science Publications 1994
 [6] B Bruegmann R Gambini J Pullin: Phys Rev Lett 68 (1992) 431: Gen
     Rel and Grav 25 (1993) 1
 [7] C Rovelli L Smolin: Phys Rev Lett 72 (1994) 446
                                       39
 [8] H Morales-Tecotl C Rovelli: Phys Rev Let 72 (1994) 3642
 [9] A Ashtekar C Rovelli L Smolin: Phys Rev Lett 69 (1992) 237; C Rovelli:
     Nucl Phys B405 (1993) 797
[10] C Rovelli L Smolin: \Discreteness of Area and Volume in quantum
     gravity" gr-qc/9411005, Nucl Phys B442 (1995) 593
[11] R Borissov C Rovelli L Smolin: \Evolution of spin network states", in
     preparation, 1995
[12] C Rovelli: \Outline of a general covariant quantum eld theory and a
     quantum theory of gravity", Pittsburgh University preprint, 1995, gr-qc
     9503067, to appear in J Math Phys, Nov 1995
[13] A Ashtekar C Isham: Class and Quant Grav 9 (1992) 1069
[14] A Ashtekar J Lewandowski in [5]. A Ashtekar D Marlof J Mour~au in
     Proceedings of the Lanczos International Centenary Conference ed D
     Brown et al SIAM publishers Philadelphia 1994; J Baez in Proceedings
     of the Lanczos International Centenary Conference, op cit; in Proceed-
     ings of the conference on Quantum Topology, eds L Crane D Yetter
     to appear; \Link invariants, functional integration, and holonomy al-
     gebras", hep-th/9301063; D Rayner: Class and Quant Grav 7 (1990)
     651
[15] A Ashtekar J Lewandowski D Marlof J Mour~au T Thiemann: \Quan-
     tum geometrodynamics" and \Coherent state transform on the space
     of connections" Penn State University preprints 1994
[16] R Penrose: in Quantum theory and beyond ed T Bastin, Cambridge U
     Press 1971
[17] R Loll: Nucl Phys B368 (1992) 121; B400 (1993) 126
[18] J Kogut L Susskind: Phys Rev D11 (1975) 395
[19] W Furmanski A Kowala: Nucl Phys B291 (1987) 594
[20] E. Witten, Commun. Math. Phys. 121 (1989) 351
[21] V Turaev O Viro: Topology 31 (1992) 865
[22] H Ooguri: Mod Phys Lett A7 (1992) 2799
                                    40
[23] L Crane D Yetter: in Quantum Topology, eds L H Kau man RA Baad-
     hio, World Scienti c Press, (1993) 120; L Crane IB Frenkel: J Math
     Phys 35 (1994) 5136; L Crane D Yetter: On algebraic structures implicit
     in topological quantum eld theories, Kansas preprint 1994
[24] TJ Foxon: \Spin networks, Turaev-Viro theory and the loop represen-
     tation" Class and Quant Grav, to appear 1995, gr-qc/9408013.
[25] C Rovelli: Phys Rev D48 (1993) 2702
[26] L Smolin: in Quantum Gravity and Cosmology, eds J Perez-Mercader
     et al, World Scienti c, Singapore 1992
[27] T Thiemann: unpublished
[28] J Baez : \ Spin Network States in Gauge Theory", Advances in
     Mathematics, to appear 1995, gr-qc/941107; \Spin Networks in non-
     perturbative quantum gravity", gr-qc 9504036
[29] A Ashtekar: Non perturbative canonical gravity, World scienti c, Sin-
     gapore 1991
[30] C Rovelli: Class Quant Grav 8 (1991) 1613
[31] A Ashtekar: Phys Rev Lett 57 (1986) 2244; Phys Rev D36 (1987) 1587
[32] N Grott C Rovelli: \Moduli spaces of intersecting knots", in prepara-
     tion
[33] R Penrose W Rindler: Spinors and Spacetime, Cambridge U Press 1984
[34] JF Barbero: \Real variables for Lorentz signature spacetimes", Penn
     State preprint CGPG-94/11-3, gr-qc/9410014
[35] M Creutz: J Math Phys 19 (1978) 2043
[36] ME Agishtein AA Migdal: Mod Phys Lett A7 (1992) 1039; Nucl Phys
     B385 (1992) 395; J Ambjorn J Jurkiewicz: Phys Lett B278 (1992) 42; H
     Hamber: Phys Rev D50 (1994) 3932; BV de Bakker J Smit: \Two point
     functions in 4d dynamical triangulations", ITFA-95-1, gr-qc/9503004;
     J Ambjorn J Juriewicz Y Watabiki, to appear in JMP, Nov 1995
[37] S Major L Smolin: in preparation

                                    41
[38] L Smolin: Linking quantum gravity and topological quantum eld theory
     to appear in J Math Phys, Nov 1995
[39] L Kau man: Knots and Physics , World Scienti c Singapore 1991
[40] M Pillin WB Schmidke J Wess: Nucl Phys B403 (1993) 223




                                   42
````
