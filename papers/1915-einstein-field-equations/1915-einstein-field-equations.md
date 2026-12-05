# The Field Equations of Gravitation (1915)

- **Author:** Albert Einstein
- **Original:** *Die Feldgleichungen der Gravitation*, Sitzungsberichte der Preussischen Akademie der Wissenschaften, 1915 (part 2), pp. 844–847 (session of 25 Nov 1915)
- **Source of this copy:** [Wikisource English translation](https://en.wikisource.org/wiki/Translation:The_Field_Equations_of_Gravitation) (original public domain; translation CC BY-SA 4.0). German: [de.wikisource](https://de.wikisource.org/wiki/Die_Feldgleichungen_der_Gravitation)
- **Why it matters:** the paper where the final, generally covariant Einstein field equations first appear (eq. 2a/6).
- **Notation:** Einstein's 1915 notation; `{iml}` is the Christoffel symbol, ϰ = 8πG/c⁴, his sign conventions differ from modern ones. Math was converted from the wikitext's `<math>` LaTeX, so it is exact.

---


The Field Equations of Gravitation

By A. Einstein

I have shown in two recently published reports, [note: Sitzungsber. XLIV, p. 778 and XLVI, p. 799, 1915] how one can arrive at field equations of gravitation, that are in agreement with the postulate of general relativity, *i.e.* which in their general form are covariant in respect to arbitrary substitutions of space-time variables.

The line of development was as follows. At first I found equations, that contain Newton's theory as approximation and that are covariant in respect to arbitrary substitutions of the determinant 1. Afterwards I found, that those equations in general correspond to covariant ones, if the scalar of the energy tensor of "matter" vanishes. The coordinate system had to be specialized in accordance with the simple rule, that $\sqrt{-g}$ is made to 1, whereby the equations of the theory experience an eminent simplification. In the course of this, however, one had to introduce the hypothesis, that the scalar of the energy tensor of matter vanishes.

Recently I find now, that one is able to dispense with hypothesis concerning the energy tensor of matter, if one fills in the energy tensor of matter into the field equations in a somehow different way than it was done in my two earlier reports. The field equations for vacuum, upon which I based the explanation of the perihelion motion of mercury, remain untouched by this modification. I give the complete consideration again at this place, so that the reader is not forced to uninterruptedly consultate the earlier reports.

From the well known Riemannian covariant of fourth rank, the following covariant of second rank is derived:


$G_{im}=R_{im}+S_{im}$    (1)



$R_{im}=-\sum\limits_{l}\frac{\partial\left\{ {im\atop l}\right\} }{\partial x_{l}}+\sum\limits_{l\rho}\left\{ {il\atop \rho}\right\} \left\{ {m\rho\atop l}\right\}$    (1a)



$S_{im}=\sum\limits_{l}\frac{\partial\left\{ {il\atop l}\right\} }{\partial x_{m}}-\sum\limits_{l\rho}\left\{ {im\atop \rho}\right\} \left\{ {\rho l\atop l}\right\}$    (1b)

We obtain the ten general covariant equations of the gravitational field in spaces, in which "matter" is absent, by putting


$G_{im}=0$    (2)


These equations can be formed in a simpler way, when one choses the reference system so that $\sqrt{-g}=1$. Then $S_{im}$ vanishes due to (1b), so that one obtains instead of (2)


$R_{im}=\sum\limits _{l}\frac{\partial\Gamma_{im}^{l}}{\partial x_{l}}+\sum\limits _{\rho l}\Gamma_{i\rho}^{l}\Gamma_{ml}^{\rho}=0$    (3)



$\sqrt{-g}=1$    (3a)


Here we put


$\Gamma_{im}^{l}=-\left\{ {im\atop l}\right\}$    (4)


which magnitudes we will denote as the "components" of the gravitational field.

If "matter" exists in the considered space, then its energy tensor appears on the right hand side of (2) or (3). We put


$G_{im}=-\varkappa\left(T_{im}-\frac{1}{2}g_{im}T\right)$    (2a)


where we put


$\sum\limits _{\rho\sigma}g^{\rho\sigma}T_{\rho\sigma}=\sum\limits _{\sigma}T_{\sigma}^{\sigma}=T$    (5)


$T$ is the scalar of the energy tensor of "matter", the right hand side of (2a) is a tensor. If we specialize the coordinate system in the ordinary way again, then we obtain instead of (2a) the equivalent equations


$R_{im}=\sum\limits _{l}\frac{\partial\Gamma_{im}^{l}}{\partial x_{l}}+\sum\limits _{\rho l}\Gamma_{i\rho}^{l}\Gamma_{ml}^{\rho}=-\varkappa\left(T_{im}-\frac{1}{2}g_{im}T\right)$    (6)



$\sqrt{-g}=1$    (3a)


Like always we assume, that the divergence of the energy tensor of matter vanishes in the sense of the general differential calculus (Momentum-Energy theorem). When specializing the coordinate choice in accordance with (3a), it follows from it, that the $T_{im}$ shall fulfill the conditions


$\sum\limits _{\lambda}\frac{\partial T_{\sigma}^{\lambda}}{\partial x_{\lambda}}=-\frac{1}{2}\sum\limits _{\mu\nu}\frac{\partial g^{\mu\nu}}{\partial x_{\sigma}}T_{\mu\nu}$    (7)


or


$\sum\limits _{\lambda}\frac{\partial T_{\sigma}^{\lambda}}{\partial x_{\lambda}}=-\sum\limits _{\mu\nu}\Gamma_{\sigma\nu}^{\mu}T_{\mu}^{\nu}$    (7a)

If one multiplies (6) by $\tfrac{\partial g^{im}}{\partial x_{\sigma}}$ and sums over $i$ and $m$, then one obtains [note: Concerning the derivation see Sitzungsber. XLIV, 1915, p. 784/785. For the following, I request the reader to use the derivations given on p. 785 for comparison.] in respect to (7) and in respect to the relation following from (3a)

{{center|$\frac{1}{2}\sum\limits _{im}g_{im}\frac{\partial g^{im}}{\partial x_{\sigma}}=-\frac{\partial lg\sqrt{-g}}{\partial x_{\sigma}}=0$}}

the conservation law for matter and the gravitational field together in the form


$\sum\limits _{\lambda}\frac{\partial}{\partial x_{\lambda}}\left(T_{\sigma}^{\lambda}+t_{\sigma}^{\lambda}\right)=0$    (8)


where $t_{\sigma}^{\lambda}$ (the "energy tensor" of the gravitational field) is given by


$\varkappa t_{\sigma}^{\lambda}=\frac{1}{2}\delta_{\sigma}^{\lambda}\sum\limits _{\mu\nu\alpha\beta}g^{\mu\nu}\Gamma_{\mu\beta}^{\alpha}\Gamma_{\nu\alpha}^{\beta}-\sum g^{\mu\nu}\Gamma_{\mu\sigma}^{\alpha}\Gamma_{\nu\alpha}^{\lambda}$    (8a)


The reasons that drove me to the introduction of the second member on the right-hand side of (2a) and (6), become clear from the following considerations, that are completely analogous to those given at the place just mentioned (p. 785).

If we multiply (6) by $g^{im}$ and sum over the indices $i$ and $m$, then we obtain after simple calculation


$\sum\limits _{\alpha\beta}\frac{\partial^{2}g^{\alpha\beta}}{\partial x_{\alpha}\partial x_{\beta}}-\varkappa(T+t)=0$    (9)


where corresponding to (5) it is put for abbreviation


$\sum\limits _{\rho\sigma}g^{\rho\sigma}t_{\rho\sigma}=\sum\limits _{\sigma}t_{\sigma}^{\sigma}=t$    (8b)


Note, that it follows from the additional term, that in (9) the energy tensor of the gravitational field occurs besides that of matter in the same way, which is not the case in equations (21) *l.c.*.

Furthermore one derives instead of equation (22) *l.c.*, in the way as it is given there by the aid of the energy equation, the relations:


$\frac{\partial}{\partial x_{\mu}}\left[\sum\limits _{\alpha\beta}\frac{\partial^{2}g^{\alpha\beta}}{\partial x_{\alpha}\partial x_{\beta}}-\varkappa(T+t)\right]=0$    (10)


From our additional term it follows, that these equations contain no new condition in respect to (9), so that concerning the energy tensor
of matter, no other presupposition has to be made than the one, that it has to be in agreement with the momentum-energy theorem.

By that, the general theory of relativity as a logical building is eventually finished. The relativity postulate in its general form that makes the space-time coordinates to physically meaningless parameters, is directed with stringent necessity to a very specific theory of gravitation that explains the perihelion motion of mercury. However, the general relativity postulate offers nothing new about the essence of the other natural processes, which wasn't already taught by the special theory of relativity. My opinion regarding this issue, recently expressed at this place, was erroneous. Any physical theory  equivalent to the special theory of relativity, can be included in the general theory of relativity by means of the absolute differential calculus, without that the latter gives any criterion for the admissibility of that theory.
