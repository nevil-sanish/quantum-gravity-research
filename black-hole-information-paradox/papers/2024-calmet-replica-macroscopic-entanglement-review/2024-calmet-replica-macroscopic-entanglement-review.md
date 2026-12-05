# Black Hole Information, Replica Wormholes, and Macroscopic Entanglement

- **Authors:** Xavier Calmet, Stephen D. H. Hsu
- **arXiv:** [2412.07807](https://arxiv.org/abs/2412.07807) (first posted 2024-12-09)
- **Local PDF:** [2024-calmet-replica-macroscopic-entanglement-review.pdf](2024-calmet-replica-macroscopic-entanglement-review.pdf)
- Body: concatenated arXiv LaTeX source (exact equations).

## Abstract

In this invited review, we discuss the evaporation of a black hole, with emphasis on the resulting macroscopically distinct patterns of Hawking radiation. The density matrix of this radiation can approach a pure final state in the form of a highly entangled macroscopic superposition state. We note that this exact property is exhibited in replica wormhole calculations, and also in quantum hair effects on Hawking radiation amplitudes. Finally, we revisit the information paradox (Mathur's theorem and firewalls), showing that it can be resolved by macroscopic entanglement.

## Full text

```latex
%%%% FILE: IJMPA-BHreview.tex
\documentclass[doublecol]{epl2} 
% or \documentclass[page-classic]{epl2} for one column style

\newcommand\emc{E=mc^{2}}
\usepackage{xcolor}
\usepackage{ulem}
\renewcommand{\baselinestretch}{1.3}
\newcommand{\cO}{{\cal O}}

\newcommand{\A}{{\text A}}
\newcommand{\B}{{\text B}}
\newcommand{\AB}{{\text{AB}}}

%\newcommand{\nc}{\newcommand}
%\nc{\beq}{\begin{equation}}
%\nc{\eeq}{\end{equation}}
%\nc{\beqa}{\begin{eqnarray}}
%\nc{\eeqa}{\end{eqnarray}}
\def\DS {D\!\!\!\!/}
\def\A { A_\mu (x) }
\def\DM {\DS_{\, (\mu)}}
\def\O {{\cal O}}
\def\ts{\thinspace}
%\def\fpi{F_{\pi}}
\def\fpi{F}

\def\gsim{\mathrel{\rlap{\lower4pt\hbox{\hskip1pt$\sim$}}
    \raise1pt\hbox{$>$}}}       %greater than or approx. symbol



% Macros
\newcommand{\gn}{G_{\rm N}}
\renewcommand{\d}{\mbox{${\rm d}$}}
\newcommand{\rs}{R_{\rm s}}
\def\p{\partial}
\def\h{{1\over 2}}
\def\be{\begin{equation}}
\def\bea{\begin{eqnarray}}
\def\ee{\end{equation}}
\def\eea{\end{eqnarray}}
\def\d{\partial}
\def\la{\lambda}
\def\eps{\epsilon}
\def\bb{\bigskip}
\def\mm{\medskip}
\newcommand{\newsection}[1]{\section{#1} \setcounter{equation}{0}}
\def\bb{$\bullet$}
\def\sq{{1\over \sqrt{2}}}
\def\sqi{{1\over \sqrt{2}}}
\def\q{\quad}
\def\z{\vert 0 \rangle}
\def\oo{\vert 1 \rangle}
\def\o{\vert 1 \rangle}
\def\d{\downarrow}
\def\u{\uparrow}




\def\h{{1\over 2}}
\def\t{\tilde}
\def\r{\rightarrow}
\def\nn{\nonumber\\}

\def\b{\bigskip}

\def\c{C^{(2)}}

\def\Tr{{\rm Tr}}

\def\gsim{\mathrel{\rlap{\lower4pt\hbox{\hskip1pt$\sim$}}

    \raise1pt\hbox{$>$}}}       %greater than or approx. symbol



\def\ts{\thinspace}
%\def\fpi{F_{\pi}}
\def\fpi{F}

\def\gsim{\mathrel{\rlap{\lower4pt\hbox{\hskip1pt$\sim$}}
    \raise1pt\hbox{$>$}}}       %greater than or approx. symbol


\def\sq{{1\over \sqrt{2}}}
\def\sqi{{1\over \sqrt{2}}}
\def\q{\quad}
\def\z{|0\rangle}
\def\o{|1\rangle}
\def\d{\downarrow}
\def\u{\uparrow}
\def\h{{1\over 2}}




\title{Black Hole Information, Replica Wormholes, and Macroscopic Entanglement} %Insert here a short version of the title if it exceeds 70 characters

\author{Xavier Calmet \thanks{E-mail: \email{x.calmet@sussex.ac.uk}}\inst{1} \and Stephen~D.~H.~Hsu\thanks{E-mail: \email{hsusteve@gmail.com}} \inst{2}}
\shortauthor{X. Calmet and S.D.H. Hsu}

\institute{                    
  \inst{1} Department of Physics and Astronomy,\\
University of Sussex, Brighton, BN1 9QH, United Kingdom\\
  \inst{2} Department of Physics and Astronomy\\ Michigan State University, East Lansing, Michigan 48823, USA
}

\pacs{04.70.Dy}{Quantum aspects of black holes, evaporation}


\abstract{
In this invited review, we discuss the evaporation of a black hole, with emphasis on the resulting macroscopically distinct patterns of Hawking radiation. The density matrix of this radiation can approach a pure final state in the form of a highly entangled macroscopic superposition state. We note that this exact property is exhibited in replica wormhole calculations, and also in quantum hair effects on Hawking radiation amplitudes. Finally, we revisit the information paradox (Mathur's theorem and firewalls), showing that it can be resolved by macroscopic entanglement.}

\begin{document}

\maketitle



\section{Introduction: Black Hole Information}

Nearly 50 years ago, Hawking argued that that black holes cause pure states to evolve into mixed states \cite{Hawking:1976ra,Hawking1976}. Based on the causal properties of (classical) black hole spacetimes, he concluded that quantum information that falls into a black hole does not re-emerge in the form of radiation. Thus, the final radiation state left after a black hole has fully evaporated must be a mixed state, even if the hole was originally formed in a pure state.

This article is a invited review of some important, but poorly understood, aspects of black hole information. It is based on work in \cite{Calmet:2021cip,Calmet:2021stu,Hsu:2013cw,Hsu:2013fra,Calmet:2024tgm,Calmet:2023gbw,Calmet:2019eof,Calmet:2022swf}, and lectures presented at a number of universities. The article is pedagogical and is meant to be accessible to students and non-specialists. Experts should consult the original literature cited above for technical details.

We emphasize that a pure final radiation state, resulting from unitary evolution of the black hole initial state, must be a macroscopic superposition state. Previous analyses of the information problem have overlooked the possibility of entanglement between these macroscopically different states. We present evidence for this entanglement, and that it allows a pure final radiation state.



\section{Phenomenology of Black Hole evaporation: recoil trajectories}

In our discussion we consider black holes much larger than the Planck mass, so that the spacetime geometry is classical to good approximation, and quantum effects are small corrections. Some important properties of the evaporation:

\smallskip
1. Emitted Hawking quanta have low energy and long wavelength, of order the size of the black hole

\smallskip
2. Evaporation takes place very slowly, with (on average) one quantum emitted per light crossing time of the hole

\smallskip
3. The spacetime curvature near the horizon of the black hole is small, and a freely falling observer should observe the flat space vacuum state

\smallskip
These properties hold because the black hole temperature (hence, typical wavelength of emitted quanta), rate of radiation emission, and the deviation of spacetime at the horizon from flat space all vanish with some power of the black hole mass in Planck units.

Energy-momentum conservation requires that the black hole recoil and shrink slightly with each emitted quantum. The hole appears to execute an approximate random walk while it evaporates. The long timescales between emissions allow a build up of displacement, so that by the time a significant fraction of its mass has evaporated, the uncertainty in its position is macroscopic: $\Delta x \sim M^2$, which is enormously larger than its original Schwarzschild radius, $r \sim M$.

Each radiation emission is described by a quantum amplitude, and {\it because quantum mechanics is linear}, the quantum state describing multiple emissions is a superposition of many possible radiation states. Consequently, the state describing the hole itself is a superposition of many macroscopically different recoil trajectories. 

Visualization of the black hole recoil trajectory provides an intuitive picture of why the usual formulations of the information paradox are incomplete: they assume a single spacetime background for the entire evaporation. Hence, entanglement {\it across} different components of the superposition state (corresponding to different recoil trajectories) are never considered.


\section{The Hilbert space of Hawking radiation}

Consider the entirety of the radiation emitted by the black hole during its evaporation. For example, if all emitted particles are massless, this radiation occupies an expanding shell with thickness equal to the black hole lifetime. Long after the black hole is gone, this radiation pattern continues to propagate toward the asymptotic boundary of spacetime. The density of individual quanta in this expanding shell is very low, except for the last burst of radiation emitted when the hole is very small and hot. 

We can consider the Hilbert space of all possible states of this radiation pattern. It is subject to a constraint on total energy, momentum, and conserved charges. But any pattern that satisfies the constraints is a possible state in the Hilbert space, and in general they correspond to different recoil trajectories of the black hole.

Given a specific spatial coarse graining scale, we can define macroscopically different patterns of states. Modulo this coarse graining, it is clear that the number of macroscopically different states in our Hilbert space is almost as large as the total radiation Hilbert space. In particular, its dimension grows like the exponential of the original area of the black hole.  

While the uncertainty $\Delta x$ in the position of the hole only grows like $\sim M^2$, the number of macroscopically different recoil trajectories clearly grows exponentially in the area, since they are in one to one correspondence with the set of macroscopically distinct radiation patterns.


\section{Density Matrix}

Now consider the density matrix $\rho$ describing the Hawking radiation state at late times. The relevant Hilbert space is the one described in the previous section.

It has been known for some time that a large number of exponentially small corrections to even a maximally mixed $\rho$ can produce an order one correction to the purity of the density matrix  \cite{Hsu:2013cw,Hsu:2013fra,Papadodimas:2012aq}. At leading order, the maximally mixed density matrix is $\rho_{ij} \sim d^{-1} \, \delta_{ij}$, where $d$ is the dimensionality of the Hilbert space. Now include corrections to the density matrix: 
\begin{equation}
\rho_{ij} \sim d^{-1} \, \delta_{ij} + \delta \rho_{ij}~~. 
\end{equation}
The leading order contribution to $\Tr [ \rho^2 ]$ is 
$$d^{-2} \, \Tr \, \delta_{ij} = d^{-1}~.$$ 
Consider $\Tr [ \delta \rho^2 ]$, where $\delta \rho$ is $d^{-1}$ times a non-sparse matrix whose entries are of order $x$. By non-sparse we mean that most or all of the entries of the matrix $\delta \rho$ are non-zero (including off-diagonal entries), reflecting widespread entanglement between radiation states. (This widespread entanglement is indicated by the wormhole configurations we discuss later, which connect any $i,j$ pair.) Here $x$ is the characteristic size of subleading corrections resulting from quantum gravitational effects. Due to the non-sparse matrix structure, multiplication of $\delta \rho$ with itself can produce entries in $\delta \rho^2$ of order $d^{-1} x^2$, so that $\Tr [ \delta \rho^2 ]$ can be as large as $x^2$. 

In earlier work on black hole evaporation the origin of the small corrections $x$ was not known. Non-perturbative effects in quantum gravity are expected to have size of order $\exp (- S)$, where $S$ is of order the black hole entropy, but no method of calculating these effects was known. 


\begin{figure}
\centering
\includegraphics[scale=.55]{figure3.png}
\caption{The entanglement entropy of the radiation state as a function of time. In the leading order Hawking calculation the entropy increases monotonically. The Page curve (black) assumes unitary evolution of the black hole and requires order one corrections to the Hawking calculation while the hole is still macroscopic - i.e., at the Page time. Wormhole calculations provide explicit examples for how this occurs.}
\label{pagecurve}
\end{figure}

Now consider the evaporation of the black hole in the presence of quantum gravity corrections $x$, such as those produced by replica wormholes. The dimensionality $d$ of the radiation Hilbert space increases as more quanta are emitted, and the entropy (area) of the black hole decreases, so that the size of quantum gravity corrections, $x \sim \exp( -S )$ increases with time. At an intermediate time (i.e., the Page time), the growing $x^2$ correction to the purity dominates the Gibbons-Hawking contribution $1/d$, which is shrinking. After this time the purity is increasing toward unity, rather than decreasing with time, in accordance with the Page curve \cite{Page:2013dx}.


\section{Replica wormholes}

In \cite{Calmet:2024tgm} we discuss recent applications of the Euclidean path integral formulation of quantum gravity to the black hole information problem \cite{Penington:2019npb,Almheiri:2019psf,Almheiri:2019qdq,Almheiri:2019yqk,Penington:2019kki,Gautason:2020tmk,Hartman:2020swn}, see, e.g., \cite{Almheiri:2020cfm} for a recent review. Our main interest is in what these results suggest about the real time physical mechanism behind unitary evaporation of black holes. In other words, what is the mechanism by which the Hawking radiation state becomes a pure state? 

There are many open questions regarding the Euclidean path integral %(EPI) 
formulation of quantum gravity, which remain unresolved \cite{Unruh:1988is,Kiefer}. However, the recent results reviewed below follow mainly from the assumption that certain wormhole configurations connecting black hole interiors are the next to leading correction to the Gibbons-Hawking saddlepoint describing a (Euclideanized) black hole.

Let $\Psi$ denote the initial state of the black hole, and $i,j$ label specific radiation states that result from Hawking evaporation. Then $\rho_{ij} = \langle i \vert \Psi \rangle \langle \Psi \vert j \rangle$ is the density matrix in the $i,j$ basis. Define the purity of the density matrix by $\Tr[\, \rho_{ij}^2 \, ]$, with pure states satisfying $\Tr[\, \rho_{ij}^2 \, ] = 1$. 


Now consider (Figure 2) two contributions to a Euclidean path integral expression for $\Tr[\, \rho_{ij}^2 \, ]$, from the Gibbons-Hawking configurations and from wormhole configurations which connect the interiors of the black holes \cite{Almheiri:2020cfm}. The former have smaller Euclidean action, but the number of wormhole configurations grows as the square of the dimensionality $d$ of the radiation Hilbert space. This is because a wormhole configuration can connect the interiors of any two different black holes $i,j$.

At early stages of evaporation, when $\log d$ is small compared to the area $A$ of the evaporating hole, the Gibbons-Hawking saddlepoint dominates: $\Tr[\, \rho_{ij}^2 \, ]  \ll 1$, and purity decreases with each emission. However as the black hole continues to evaporate, the wormhole contribution begins to dominate. Late in the evaporation process ($\log d > A$), $\Tr[\, \rho_{ij}^2 \, ]$ increases, potentially approaching unity, indicating a pure final state. The transition between dominance of the Gibbons-Hawking configuration and the wormhole configurations is expected to occur at the Page time \cite{Almheiri:2020cfm,Almheiri:2019hni}.


In some low-dimensional models the replica wormhole calculation can be carried out explicitly, with the desired results. Further, these calculations reproduce the island formula involving quantum extremal surfaces (related to the Ryu-Takayanagi formula \cite{Ryu:2006bv}) \cite{Penington:2019npb,Almheiri:2019psf,Almheiri:2019yqk}. However, this does not directly reveal the physical mechanism (i.e., in real time) that allows the Hawking radiation states to encode the black hole quantum state $\Psi$.



\begin{figure}
    \centering
    \includegraphics[width=1\linewidth]{figure.png}
    \caption{Two saddlepoints which contribute to the Euclidean path integral expression for the purity $\Tr\, \rho^2 \,$ in quantum gravity. On the left, the Gibbons-Hawking saddlepoint constructed from Euclideanized black hole spacetimes. On the right, the wormhole configuration connecting black hole interiors.}
    \label{saddlepoints}
\end{figure}
 
The wormhole calculation only involves long wavelength, low energy physics. It does not rely on a specific UV completion of quantum gravity. Hence the corresponding real time physical picture is likely to depend only on the long wavelength properties of quantum gravity. These should be manifest in effective field theory, which has been used to demonstrate the existence of quantum hair \cite{Calmet:2021stu,Calmet:2021cip,Calmet:2019eof,Calmet:2022swf,Calmet:2023gbw}. Quantum hair allows Hawking evaporation amplitudes to depend on the internal state of the black hole, as we discuss in section 3.

The combinatorial property that allows the wormhole configurations to dominate the path integral at large $d$ (late in the evaporation process) reflects the fact that a wormhole can connect {\it any} two black hole interiors. Specific wormhole solutions only depend on the semiclassical properties of the interiors.
\begin{figure}
\centering
\includegraphics[scale=0.5]{figure1.png}
\caption{Two possible recoil trajectories of the black hole as it evaporates. The number of such trajectories is, modulo a choice of coarse graining, in 1-1 correspondence with the set of radiation patterns. Therefore the number of distinct trajectories is exponential in the initial area of the black hole. Each recoil trajectory corresponds to a distinct background spacetime, and the set of coordinate transformations required to place the black hole at the origin of the Penrose diagram is different for each trajectory.}
\label{recoil1}
\end{figure}


\begin{figure}
\centering
\includegraphics[scale=0.6]{figure2.png}
\caption{Each radiation pattern, due to conservation of energy-momentum-spin, corresponds to a different black hole recoil trajectory. The radiation state at late times is a superposition of macroscopically different patterns. Consequently, the quantum gravity state describing the evaporation is a superposition of macroscopically different spacetimes - one for each distinct recoil trajectory.}
\label{recoil2}
\end{figure}
As we discussed earlier, different radiation states $i,j$ generally correspond to macroscopically different recoil trajectories of the black hole \cite{Page:1979tc}. At late times the uncertainty in the center of mass position of the hole is of order its initial mass in Planck units: $\Delta x \sim M^2$, which is enormously larger than the original Schwarzschild radius $R \sim M$. Different recoil trajectories, i.e., distinct spacetime backgrounds, are typically subsumed into a single Penrose diagram for purposes of visualization, but in fact each radiation pattern leads to a different center of mass position, recoil momentum, and precise internal state of the hole as time progresses. The coordinate transformation required to place the black hole at the origin of the Penrose coordinates is different for each recoil trajectory.

However, the semiclassical geometry of the black hole interior should be roughly independent of the center of mass position of the hole, its velocity, and microscopic aspects of the state of the emitted radiation. For example, two typical black holes located at $x_1$ and $x_2$ due to different recoil trajectories nevertheless have similar semiclassical internal geometry, and can be connected by a wormhole whose action is independent of $( x_1 - x_2 )$. We expect that the wormhole dynamics (i.e., Euclidean action of a specific solution) is, to leading order, invariant under the specific nature of typical $i,j$ states. This property is explicit in low-dimensional calculations \cite{Penington:2019npb,Almheiri:2019psf,Almheiri:2019yqk}.

Thus, the replica wormhole picture, in which large numbers of $i,j$ pairs overcome exponential suppression from larger Euclidean action, {\it implies} that $\rho_{ij}$ at late times describes a superposition state of macroscopically different spacetimes. Each black hole recoil trajectory corresponds to a different spacetime, but wormholes connect any pair of them via the black hole interiors. This has important consequences for firewall and monogamy of entanglement constructions, as we discuss below.

In some proposed interpretations of the wormhole results, it is suggested that modes in the entanglement wedge (i.e., inside the black hole) be {\it identified} with radiation modes. This requires not just nonlocality across the horizon (i.e., perhaps the Euclidean wormholes from the path integral calculation indicate the presence of wormholes in Minkowski spacetime that transport information across the horizon), but something even stronger: a kind of holographic identification of modes inside and outside the hole \cite{Maldacena:2013xja}. Below we note that quantum hair allows radiation modes produced in Hawking evaporation to {\it encode} the interior information while still remaining independent degrees of freedom. 

Both replica wormhole and quantum hair approaches imply that radiation states $\rho_{ij}$ are entangled macroscopic superpositions of different spacetimes. As we explain later, this {\it invalidates} firewall and monogamy of entanglement constructions which play an important role in consideration of physical mechanisms for purification of the radiation state. 

While replica wormholes provide a plausible means to compute the quantum gravity effects $x$ which purify the density matrix $\rho$, we still lack a real time physical understanding of this process. We will next discuss what low energy effective field theory applied to Lorentzian quantum gravity tells us about black hole evaporation.



\section{Macroscopic Entanglement from Quantum Hair}

Calculations using the Vilkovisky-DeWitt effective field theory of quantum gravity show that the quantum state of the external gravity field depends on the internal state of the black hole \cite{Calmet:2021stu,Calmet:2021cip,Calmet:2019eof,Calmet:2023gbw,Calmet:2022swf}. The causal structure of the {\it classical} black hole spacetime does not govern these quantum effects, which we refer to as quantum hair. Quantum hair affects Hawking evaporation, allowing radiation amplitudes to depend on the internal state of the hole \cite{Calmet:2021stu,Calmet:2021cip,Calmet:2019eof,Calmet:2022swf,Calmet:2023gbw}. 

The example that can be treated most explicitly is that of a spherically symmetric, pressureless dust ball that collapses to form a black hole. In that specific example, we can use the  Vilkovisky-DeWitt effective field theory of quantum gravity to compute corrections to the exterior metric. These corrections depend on the density profile of the dust ball. In classical general relativity, Birkhoff's theorem and spherical symmetry imply that the classical metric can only depend on the total mass and cannot depend on the density profile. This is the simplest example of information about the interior of the hole that is available outside the horizon, due entirely to quantum gravity effects. It has further been demonstrated that these quantum corrections influence Hawking radiation amplitudes \cite{Calmet:2023gbw}. 

One can also make more general arguments which suggest that the entire quantum state of a compact object is manifested in the quantum state of the gravity field sourced by that object \cite{Raju:2020smc}.

Under the assumption that Hawking radiation amplitudes, via quantum hair, depend on the internal black hole state, we can use simple quantum mechanics to construct the final pure radiation state as a function of the original black hole state $\Psi$. The radiation state is a linear function of the black hole state, and $\Psi$ can, in principle, be reconstructed from the radiation state.

However, the radiation state is a complex macroscopic superposition state. The development of this state over time cannot be described with reference to a single background geometry. As we mentioned in the last section, this is also a feature of the path integral computation using replica wormholes.   

Let $\psi_g (E)$ be the asymptotic state of the gravity field sourced by a compact object (the black hole), which is an energy eigenstate with eigenvalue $E$. Each distinct energy eigenstate of the compact source produces a different quantum state of its gravity field. There are $\sim \exp S$ such eigenstates. (We make the plausible assumption that there are no accidental degeneracies in the energy spectrum. In the presence of such, the Hawking amplitudes given below can depend on more complicated aspects of the quantum state.)

A semiclassical matter configuration is a superposition of energy eigenstates 
\begin{equation}
\Psi = \sum_n c_n \psi_n~~,   
\label{Psi}
\end{equation}    
with support concentrated in some narrow band of energies (i.e., reflected in the coefficients $c_n$). Here $\psi_n$ are energy eigenstates with eigenvalues $E_n$.
The resulting gravity state $\psi_g$ (i.e., the state of the gravity field sourced by the semiclassical object above) is itself a superposition state: 
\begin{equation}
\psi_g = \sum_n c_n \psi_g (E_n) \equiv \sum_n c_n ~\vert \, g(E_n) \, \rangle
\end{equation} 

When the black hole emits the first radiation quantum $r_1$ the state describing its {\it exterior} evolves into the state on the right, below:
\begin{equation}
    \sum_n c_n ~\vert \, g(E_n) \, \rangle ~\rightarrow~ \sum_n \sum_{r_1} c_n ~ \alpha (E_n, r_1) ~ \vert \, g(E_n - \Delta_1), r_1 \rangle 
    \label{rad1} ~~. 
\end{equation}
Here $\alpha (E, r)$ is the amplitude for a black hole in energy eigenstate $E$ to emit a radiation quantum with quantum numbers $r$. We suppress other quantum numbers of the hole, such as its charge, angular momentum, etc. $\alpha (E, r)$ is computable, at least in principle. It depends both on the state $r$ of the emitted quantum and of the black hole through its energy eigenvalue $E$. The amplitude can depend on $E$ because of quantum hair. Explicit computations demonstrate that, in violation of classical no hair theorems, features of the black hole internal state are manifested in the quantum hair \cite{Calmet:2021stu,Calmet:2021cip,Calmet:2019eof,Calmet:2022swf}.

In this notation $g$ refers to the exterior geometry and $r_1$ to the radiation. The next emission leads to
\begin{eqnarray}
\label{rad2}
    \sum_n \sum_{r_1,r_2} c_n ~ \alpha (E_n, r_1) ~ \alpha (E_n - \Delta_1, r_2) ~ \nonumber \\
    \times ~~ \vert \, g(E_n - \Delta_1 - \Delta_2), r_1, r_2 \rangle 
    %\label{evolution2} ~~, 
\end{eqnarray}
and the final radiation state is
\begin{eqnarray}
%\label{evolution3}
\label{rad3}
\sum_n \sum_{r_1,r_2,\ldots,r_N} c_n ~\alpha(E_n, r_1) ~\alpha(E_n - \Delta_1, r_2) ~ 
\nonumber \\
~ \times ~~
\alpha(E_n - \Delta_1 - \Delta_2, r_3 ) ~
\cdots ~ \vert \, r_1 ~ r_2 ~ \cdots ~ r_N \rangle ~. 
\end{eqnarray} 

Compare this to the radiation produced by thermal evaporation. At each step, the emission amplitudes differ from thermal by a small amount, because they can depend on the specific internal state of the hole (and not just on the quantities corresponding to classical hair). These corrections are small - they are suppressed by $S^{-k}$ and $\exp(-S)$, where $S$ is the entropy of the hole. These factors arise, respectively, from the perturbative suppression of quantum hair in the  Vilkovisky-DeWitt effective field theory calculation, and because energy eigenvalue splittings of nearby states of a black hole are of order $\exp(-S)$. 

The {\it statistical features} of the radiation pattern (distribution of energy densities, etc.) and the black hole recoil trajectory (e.g., uncertainty $\Delta x (t)$ in center of mass position as evaporation proceeds) corresponding to (\ref{rad3}) differ only slightly from the case of random thermal Hawking emission. The difference is that, due to quantum hair and the resulting coherent amplitudes $\alpha (E, r)$, the state (\ref{rad3}) is related to the original state of the black hole $\Psi$ via a unitary transformation - indeed, the final state is fully determined by the coefficients $c_n$ from (\ref{Psi}).

At intermediate stages of the evaporation, the internal state of the black hole appears in equations 
(\ref{rad1})--(\ref{rad2}), via the external gravity state $\vert \, g(E_n) \, \rangle$, which depends on the black hole energy $E_n$. Tracing over this information yields a mixed density matrix $\rho$ which has the non-sparse property discussed in Section 2: it connects all possible radiation states $i,j$, which correspond here to the sum over $r_1, r_2, \ldots$ When the hole has completely evaporated we are left with the pure state in (\ref{rad3}).

The reader may be familiar with results such as Mathur's theorem or firewall constructions that claim to show that small corrections cannot solve the information paradox. Below we will explain why the evolution described above, which is explicitly unitary, is not excluded by these results. The reason is that the radiation state is only pure if one considers {\it all branches} of (\ref{rad3}) - these describe emission of the $k$-th quanta taking place on macroscopically different background spacetimes - i.e., evaporation from black holes with different recoil trajectories - the holes may be in different locations with different velocities when the $k$-th emission occurs! 

The constructions we review below are performed on a single background spacetime and do not contemplate entanglement between different geometries. However, both the quantum hair and replica wormhole results suggest that such entanglement is central to reproducing the Page curve and to restoration of purity.

\section{Mathur theorem and Firewalls}

Mathur's theorem \cite{Mathur:2009hf,Mathur:2011uj} provides the clearest formulation of the information paradox. Subject to its assumptions, the entanglement entropy of the emitted radiation is shown to increase monotonically, even in the presence of small quantum corrections. The main assumption is that the black hole interior is causally disconnected from the region just outside the horizon where the Hawking modes originate. In this picture, after $N$ quanta are emitted we have a state of the form
\begin{eqnarray}
|\Psi\rangle ~\approx~ |\psi\rangle_M &\otimes&     \Big(  \z_{e_1}\z_{b_1}+ \o_{e_1}\o_{b_1}\Big)\cr
&\otimes&  \Big(  \z_{e_2}\z_{b_2}+ \o_{e_2}\o_{b_2}\Big)\cr
&\dots&\cr
&\otimes& \Big( \z_{e_N}\z_{b_N}+ \o_{e_N}\o_{b_N}\Big)~,
\label{six} \nonumber
\end{eqnarray}
where $b_i$ are Hawking modes and $e_i$ are modes that fall behind the horizon. The entanglement between $e,b$ modes leads to increasing entanglement between the interior and modes which escape to infinity: hence, increasing entanglement entropy after tracing over the interior. This leads to the Hawking information paradox once the black hole evaporates completely. In his formulation the initial matter state appears in  a tensor product with all the other quanta, since the pair creation happens far away. 

However, the analysis above is confined to one background spacetime: the $e,b$ modes are {\it defined} as excitations on this background. The possibility of entanglement between these degrees of freedom and other radiation modes which are emitted on {\it other} branches of the state (\ref{rad3}) are not considered.

This differs from the physical picture implied by quantum hair (cf. equations (\ref{rad1}--{\ref{rad3}})), and also by the replica wormhole calculation. As we have emphasized, both suggest that purification of the radiation state results from entanglement between radiation states $i,j$, where $i$ and $j$ may represent different spacetime backgrounds.  

Now let us consider the AMPS firewall construction \cite{Almheiri:2012rt,Almheiri:2013hfa}. The AMPS set-up also considers only a subset of the space of radiation states spanned by $i$ and $j$. On a {\it fixed} spacetime background, they define the following: A = a set of modes in the black hole interior, B = near horizon exterior modes (late time radiation), C = early radiation. Let $X \asymp Y$ denote {\it X strongly entangled with Y}. 

1. The equivalence principle (i.e., normal vacuum fluctuations near the horizon of a large hole) implies $A \asymp B$. This is analogous to Mathur's entangled $e,b$ states above, with $A$ modes originating as $e$ modes, which are highly entangled with outgoing $b$ modes $\in B$. 

2. Purity of the final radiation state requires: $B \asymp  C$. That is, for the late radiation $B$ to purify the early radiation $C$, the two must be highly entangled.

Because $B$ cannot be strongly entangled with {\it both} $A$ and $C$ (due to monogamy of entanglement), we have to give up either the equivalence principle (i.e., normal QFT state near the horizon; deviation from this is the so-called ``firewall'' ), or purity of the final radiation state. 

However, the set of radiation states in our earlier discussion, labeled by $i,j$, is much larger than the set of modes considered by AMPS, which are defined with respect to a fixed spacetime geometry. There is an alternative to assumption 2 above: the radiation state on any {\it fixed} background evolves into a {\it mixed} state. Purity only results when entanglement between all modes, emitted from black holes with different recoil trajectories, are taken into account. This is apparent from equations (\ref{rad1}--\ref{rad3}), since the pure final state involves all such modes, and also suggested by the fact that replica wormholes can connect the interiors of two black holes that have had very different recoil trajectories.

Finally, let us address an erroneous argument that claims the macroscopic superposition aspect of the final radiation state does not affect the firewall construction. The erroneous claim is as follows: 

\begin{quote}
The uncertainty in the center of mass location of the black hole only grows like a polynomial in the mass (i.e., as $M^2$). This implies that only a negligible amount of quantum information is connected to the recoil trajectory of the hole, and it is irrelevant to the firewall construction and the information paradox.
\end{quote}

This claim focuses on the final uncertainty in position of the black hole, but ignores the exponentially many {\it recoil trajectories}. The fact that there are $\sim \exp A$ recoil trajectories is obvious given that the recoils are in direct correspondence to distinct patterns of radiation emission. Two different $k$-th Hawking quanta (emitted with different energy, momentum, mass, charge) cause distinct $k$-th perturbations to the recoil trajectory. While the final uncertainty in the black hole position only grows like a polynomial in its initial mass, the number of paths it could have followed (recoil trajectories) is exponential in its original area.

We discuss recoil trajectories mainly because they provide vivid imagery of the evaporation process. In fact, we could simply observe that macroscopically different radiation patterns must decohere from each other, leading to the possibility of entanglements across the very high dimensional radiation Hilbert space. These have not been considered in earlier formulations of the information paradox.


\section{Complementarity}

In some proposed interpretations of the wormhole results, it is suggested that modes in the entanglement wedge (i.e., inside the black hole) be {\it identified} with radiation modes. This requires not just nonlocality across the horizon (i.e., perhaps the Euclidean wormholes from the path integral calculation indicate the presence of wormholes in Minkowksi spacetime that transport information across the horizon), but something even stronger: a kind of holographic identification of modes inside and outside the hole \cite{Maldacena:2013xja}. In the past, related ideas have also been referred to as black hole complementarity \cite{tHooft:1990fkf,Susskind:1993if}.

Evaporation in the presence of quantum hair leads to equations (\ref{rad1}--\ref{rad3}), in which the radiation state {\it encodes} the original black hole pure state $\Psi = \sum_n c_n \psi_n$. In fact, the final expression for the radiation state (\ref{rad3}) is {\it linear} in the coefficients $c_n$. Measurements of the radiation state can recover the $c_n$ and hence the original state $\Psi$. We see that it is {\it not necessary to identify} the radiation modes with the interior modes in the entanglement wedge. The radiation modes are independent degrees of freedom, but their final state is determined by the initial state $\Psi$ via unitary evolution.

It has been suggested that some kind of complementarity between the experiences of observers who do or do not fall into the hole must play a role in the resolution of the information paradox \cite{tHooft:1990fkf,Susskind:1993if}. The subjective experience of an observer who falls into a black hole must be reconciled with the requirement that an observer at infinity sees a pure final radiation state. We can now see that this complementarity is between observers of two types. One type experiences decoherence (and hence observes the hole on only {\it one} of its exponentially many different recoil trajectories), falls behind the horizon (no drama or firewall), and believes that black hole evaporation leads to a mixed radiation state. Another observer at infinity, who is hypothetically not subject to decoherence, can make precise measurements across the entire radiation Hilbert space (i.e., can detect entanglement across macroscopically different patterns of radiation), and can reach the complementary conclusion that the radiation is in a pure state.

\section{Conclusions}

After 50 years there is a growing consensus that Hawking's original argument that black holes cause pure states to evolve into mixed states is not correct. His calculations did not account for quantum gravitational effects, but those were long thought to be too small to purify the final radiation state. In constructing the paradox, we can restrict analysis to scenarios involving a large, semiclassical black hole. In this context the quantum corrections are expected to be suppressed by powers of the black hole mass, or even exponentially small in its area (i.e., for non-perturbative effects). However, as we have emphasized, the large dimensionality of the radiation Hilbert space (which is exponentially large in the area of the black hole) can enhance the effect of otherwise small corrections to Hawking's approximations. Small entanglements, spread over the entire Hilbert space, can purify the final state.

Recent work using the replica wormhole approximation to the Euclidean path integral suggests that Hawking radiation from a black hole approaches a pure state, preserving unitarity. 

We have emphasized that these results depend on the ability of wormholes to connect black hole interiors corresponding to any pair of typical radiation states $i,j$. This implies that the density matrix $\rho_{ij}$ approaches a superposition of spacetimes that result from radically different black hole recoil trajectories. In other words, purification of the radiation state occurs across many branches of a macroscopic superposition state. We showed that this invalidates both the Mathur \cite{Mathur:2009hf,Mathur:2011uj} and AMPS (firewall)  \cite{Almheiri:2012rt,Almheiri:2013hfa} constructions, which assume a single spacetime background. Consequently, speculative ideas such as black hole complementarity are not necessary to resolve the paradox: the final radiation state {\it encodes} the black hole quantum state, but the radiation modes remain independent degrees of freedom - they do not need to be identified with modes behind the horizon.

Euclidean wormholes (modulo unresolved issues with the path integral itself) allow one to directly calculate quantities such as the purity $\Tr[\, \rho_{ij}^2 \, ]$ of the radiation state. However, they do not allow one to calculate the quantum state of the radiation, and they do not directly reveal the physical, real time mechanism that allows the internal state of the black hole to influence Hawking radiation amplitudes. 

We discussed quantum hair on black holes, whose existence can be deduced using the Vilkovisky-DeWitt effective field theory in Minkowski spacetime \cite{Calmet:2021stu,Calmet:2021cip,Calmet:2019eof,Calmet:2022swf}. Quantum hair affects Hawking amplitudes \cite{Calmet:2023gbw}, and once its presence is accounted for we can explicitly follow the unitary time evolution of the quantum state of black hole plus radiation. Because this evolution is unitary, the entanglement entropy of the radiation follows the Page curve. At intermediate times the density matrix has the same non-sparse character as suggested by wormhole effects.

Both the quantum hair and replica wormhole pictures suggest that purity of the final radiation state is only recovered when one considers entanglement across all branches of a macroscopic superposition state. 







%\newpage




\acknowledgments
The work of X.C. is supported in part  by the Science and Technology Facilities Council (grants numbers ST/T00102X/1 and ST/T006048/1).



\begin{thebibliography}{0}

\bibitem{Hawking:1976ra}
S.~W.~Hawking,
%``Breakdown of Predictability in Gravitational Collapse,''
Phys. Rev. D \textbf{14}, 2460-2473 (1976)
doi:10.1103/PhysRevD.14.2460.

\bibitem{Hawking1976} 
%\cite{Hawking:1976de}
%\bibitem{Hawking:1976de}
S.~W.~Hawking,
%``Black Holes and Thermodynamics,''
Phys. Rev. D \textbf{13} (1976), 191-197
doi:10.1103/PhysRevD.13.191.

\bibitem{Calmet:2021cip}
X.~Calmet and S.~D.~H.~Hsu,
%``Quantum hair and black hole information,''
Phys. Lett. B \textbf{827} (2022), 136995
doi:10.1016/j.physletb.2022.136995
[arXiv:2112.05171 [hep-th]].

%\cite{Calmet:2021stu}
\bibitem{Calmet:2021stu}
X.~Calmet, R.~Casadio, S.~D.~H.~Hsu and F.~Kuipers,
%``Quantum Hair from Gravity,''
Phys. Rev. Lett. \textbf{128} (2022) no.11, 111301
doi:10.1103/PhysRevLett.128.111301
[arXiv:2110.09386 [hep-th]].



\bibitem{Hsu:2013cw}
S.~D.~H.~Hsu,
%``Macroscopic superpositions and black hole unitarity,''
[arXiv:1302.0451 [hep-th]].

\bibitem{Hsu:2013fra}
S.~D.~H.~Hsu,
%``Factorization of unitarity and black hole firewalls,''
[arXiv:1308.5686 [hep-th]].

%\cite{Calmet:2024tgm}
\bibitem{Calmet:2024tgm}
X.~Calmet and S.~D.~H.~Hsu,
%``Replica Wormholes and Quantum Hair,''
[arXiv:2404.02331 [hep-th]].


%\cite{Calmet:2023gbw}
\bibitem{Calmet:2023gbw}
X.~Calmet, S.~D.~H.~Hsu and M.~Sebastianutti,
%``Quantum gravitational corrections to particle creation by black holes,''
Phys. Lett. B \textbf{841} (2023), 137820
doi:10.1016/j.physletb.2023.137820
[arXiv:2303.00310 [hep-th]].

%\cite{Calmet:2019eof}
\bibitem{Calmet:2019eof}
X.~Calmet, R.~Casadio and F.~Kuipers,
%``Quantum Gravitational Corrections to a Star Metric and the Black Hole Limit,''
Phys. Rev. D \textbf{100} (2019) no.8, 086010
doi:10.1103/PhysRevD.100.086010
[arXiv:1909.13277 [hep-th]].




%\cite{Calmet:2022swf}
\bibitem{Calmet:2022swf}
X.~Calmet and S.~D.~H.~Hsu,
%``A brief history of Hawking's information paradox,''
EPL \textbf{139} (2022) no.4, 49001
doi:10.1209/0295-5075/ac81e8
[arXiv:2207.08671 [hep-th]].



%\cite{Papadodimas:2012aq}
\bibitem{Papadodimas:2012aq}
K.~Papadodimas and S.~Raju,
%``An Infalling Observer in AdS/CFT,''
JHEP \textbf{10}, 212 (2013)
doi:10.1007/JHEP10(2013)212
[arXiv:1211.6767 [hep-th]].
%311 citations counted in INSPIRE as of 03 Apr 2022

%\cite{Page:2013dx}
\bibitem{Page:2013dx}
D.~N.~Page,
%``Time Dependence of Hawking Radiation Entropy,''
JCAP \textbf{09} (2013), 028
doi:10.1088/1475-7516/2013/09/028
[arXiv:1301.4995 [hep-th]].





%\cite{Penington:2019npb}
\bibitem{Penington:2019npb}
G.~Penington,
%``Entanglement Wedge Reconstruction and the Information Paradox,''
JHEP \textbf{09} (2020), 002
doi:10.1007/JHEP09(2020)002
[arXiv:1905.08255 [hep-th]].


%\cite{Almheiri:2019psf}
\bibitem{Almheiri:2019psf}
A.~Almheiri, N.~Engelhardt, D.~Marolf and H.~Maxfield,
%``The entropy of bulk quantum fields and the entanglement wedge of an evaporating black hole,''
JHEP \textbf{12} (2019), 063
doi:10.1007/JHEP12(2019)063
[arXiv:1905.08762 [hep-th]].

%\cite{Almheiri:2019qdq}
\bibitem{Almheiri:2019qdq}
A.~Almheiri, T.~Hartman, J.~Maldacena, E.~Shaghoulian and A.~Tajdini,
%``Replica Wormholes and the Entropy of Hawking Radiation,''
JHEP \textbf{05} (2020), 013
doi:10.1007/JHEP05(2020)013
[arXiv:1911.12333 [hep-th]].

%\cite{Almheiri:2019yqk}
\bibitem{Almheiri:2019yqk}
A.~Almheiri, R.~Mahajan and J.~Maldacena,
%``Islands outside the horizon,''
[arXiv:1910.11077 [hep-th]].

\bibitem{Penington:2019kki}
G.~Penington, S.~H.~Shenker, D.~Stanford and Z.~Yang,
%``Replica wormholes and the black hole interior,''
JHEP \textbf{03} (2022), 205
doi:10.1007/JHEP03(2022)205
[arXiv:1911.11977 [hep-th]].


\bibitem{Gautason:2020tmk}
F.~F.~Gautason, L.~Schneiderbauer, W.~Sybesma and L.~Thorlacius,
%``Page Curve for an Evaporating Black Hole,''
JHEP \textbf{05}, 091 (2020)
doi:10.1007/JHEP05(2020)091
[arXiv:2004.00598 [hep-th]].


%\cite{Hartman:2020swn}
\bibitem{Hartman:2020swn}
T.~Hartman, E.~Shaghoulian and A.~Strominger,
%``Islands in Asymptotically Flat 2D Gravity,''
JHEP \textbf{07} (2020), 022
doi:10.1007/JHEP07(2020)022
[arXiv:2004.13857 [hep-th]].

%\cite{Almheiri:2020cfm}
\bibitem{Almheiri:2020cfm}
A.~Almheiri, T.~Hartman, J.~Maldacena, E.~Shaghoulian and A.~Tajdini,
%``The entropy of Hawking radiation,''
Rev. Mod. Phys. \textbf{93} (2021) no.3, 035002
doi:10.1103/RevModPhys.93.035002
[arXiv:2006.06872 [hep-th]].

%\cite{Unruh:1988is}
\bibitem{Unruh:1988is}
W.~G.~Unruh,
%``Quantum Coherence, Wormholes, and the Cosmological Constant,''
Phys. Rev. D \textbf{40} (1989), 1053
doi:10.1103/PhysRevD.40.1053.
%39 citations counted in INSPIRE as of 01 Dec 2024

%\cite{Kiefer:2014sfr}
\bibitem{Kiefer}
C.~Kiefer,
``Quantum Gravity,'' Third edition, Oxford Univ. Press, Oxford 2012, pp 432,
10.1093/acprof:oso/9780199585205.001.0001.




%\cite{Almheiri:2019hni}
\bibitem{Almheiri:2019hni}
A.~Almheiri, R.~Mahajan, J.~Maldacena and Y.~Zhao,
%``The Page curve of Hawking radiation from semiclassical geometry,''
JHEP \textbf{03} (2020), 149
doi:10.1007/JHEP03(2020)149
[arXiv:1908.10996 [hep-th]].

\bibitem{Ryu:2006bv}
S.~Ryu and T.~Takayanagi,
%``Holographic derivation of entanglement entropy from AdS/CFT,''
Phys. Rev. Lett. \textbf{96}, 181602 (2006)
doi:10.1103/PhysRevLett.96.181602
[arXiv:hep-th/0603001 [hep-th]].







%\cite{Page:1979tc}
\bibitem{Page:1979tc}
D.~N.~Page,
%``IS BLACK HOLE EVAPORATION PREDICTABLE?,''
Phys. Rev. Lett. \textbf{44} (1980), 301
doi:10.1103/PhysRevLett.44.301.

%\cite{Maldacena:2013xja}
\bibitem{Maldacena:2013xja}
J.~Maldacena and L.~Susskind,
%``Cool horizons for entangled black holes,''
Fortsch. Phys. \textbf{61} (2013), 781-811
doi:10.1002/prop.201300020
[arXiv:1306.0533 [hep-th]].

 
\bibitem{Raju:2020smc}
S.~Raju,
%``Lessons from the Information Paradox,''
Phys. Rept. \textbf{943} (2022), 1-80
doi:10.1016/j.physrep.2021.10.001
[arXiv:2012.05770 [hep-th]].














%\cite{Mathur:2009hf}
\bibitem{Mathur:2009hf}
S.~D.~Mathur,
%``The Information paradox: A Pedagogical introduction,''
Class. Quant. Grav. \textbf{26} (2009), 224001
doi:10.1088/0264-9381/26/22/224001
[arXiv:0909.1038 [hep-th]].

%\cite{Mathur:2011uj}
\bibitem{Mathur:2011uj}
S.~D.~Mathur,
%``What the information paradox is not,''
[arXiv:1108.0302 [hep-th]].




\bibitem{Almheiri:2012rt}
%\bibitem{Almheiri:2012rt}
A.~Almheiri, D.~Marolf, J.~Polchinski and J.~Sully,
``Black Holes: Complementarity or Firewalls?,''
JHEP \textbf{02} (2013), 062
doi:10.1007/JHEP02(2013)062
[arXiv:1207.3123 [hep-th]].

\bibitem{Almheiri:2013hfa}
A.~Almheiri, D.~Marolf, J.~Polchinski and J.~Sully,
``An Apologia for Firewalls,''
JHEP \textbf{09} (2013), 018
doi:10.1007/JHEP09(2013)018
[arXiv:1304.6483 [hep-th]].



%\cite{tHooft:1990fkf}
\bibitem{tHooft:1990fkf}
G.~'t Hooft,
%``The black hole interpretation of string theory,''
Nucl. Phys. B \textbf{335}, 138-154 (1990)
doi:10.1016/0550-3213(90)90174-C.

%\cite{Susskind:1993if}
\bibitem{Susskind:1993if}
L.~Susskind, L.~Thorlacius and J.~Uglum,
%``The Stretched horizon and black hole complementarity,''
Phys. Rev. D \textbf{48} (1993), 3743-3761
doi:10.1103/PhysRevD.48.3743
[arXiv:hep-th/9306069 [hep-th]].


















\end{thebibliography}

\end{document}

%\cite{Buniy:2020dux}
%\bibitem{Buniy:2020dux}
%R.~V.~Buniy and S.~D.~H.~Hsu,
%``Macroscopic Superposition States in Isolated Quantum Systems,''
%Found. Phys. \textbf{51} (2021) no.4, 85
%doi:10.1007/s10701-021-00477-2
%[arXiv:2011.11661 [quant-ph]].



%\bibitem{R1}
%A.~Laddha, S.~G.~Prabhu, S.~Raju and P.~Shrivastava,
%``The Holographic Nature of Null Infinity,''
%SciPost Phys. \textbf{10}, no.2, 041 (2021)
%doi:10.21468/SciPostPhys.10.2.041
%[arXiv:2002.02448 [hep-th]].

%\bibitem{R2}
%C.~Chowdhury, O.~Papadoulaki and S.~Raju,
%``A physical protocol for observers near the boundary to obtain bulk information in quantum gravity,''
%SciPost Phys. \textbf{10}, no.5, 106 (2021)
%doi:10.21468/SciPostPhys.10.5.106
%[arXiv:2008.01740 [hep-th]].

%\bibitem{R3}
%C.~Chowdhury, V.~Godet, O.~Papadoulaki and S.~Raju,
%``Holography from the Wheeler-DeWitt equation,''
%[arXiv:2107.14802 [hep-th]].
  
 



%\cite{Giddings:2005id}
\bibitem{Giddings:2005id}
S.~B.~Giddings, D.~Marolf and J.~B.~Hartle,
%``Observables in effective gravity,''
Phys. Rev. D \textbf{74} (2006), 064018
doi:10.1103/PhysRevD.74.064018
[arXiv:hep-th/0512200 [hep-th]].


%\cite{Bena:2022ldq}
\bibitem{Bena:2022ldq}
I.~Bena, E.~J.~Martinec, S.~D.~Mathur and N.~P.~Warner,
``Snowmass White Paper: Micro- and Macro-Structure of Black Holes,''
[arXiv:2203.04981 [hep-th]].

%\cite{Martinec:2022lsb}
\bibitem{Martinec:2022lsb}
E.~J.~Martinec,
%``Trouble in Paradox,''
[arXiv:2203.04947 [hep-th]].

%\cite{Calmet:2021cip}



  
 
\bibitem{Bao:2017who}
N.~Bao, S.~M.~Carroll, A.~Chatwin-Davies, J.~Pollack and G.~N.~Remmen,
%``Branches of the Black Hole Wave Function Need Not Contain Firewalls,''
Phys. Rev. D \textbf{97}, no.12, 126014 (2018)
doi:10.1103/PhysRevD.97.126014
[arXiv:1712.04955 [hep-th]].











%\cite{Hsu:2009ve}
\bibitem{Hsu:2009ve}
S.~D.~H.~Hsu and D.~Reeb,
%``Black holes, information and decoherence,''
Phys. Rev. D \textbf{79} (2009), 124037
doi:10.1103/PhysRevD.79.124037
[arXiv:0903.2258 [gr-qc]].


\bibitem{vNeumann}
J.~ von Neumann,  
%Beweis des Ergodensatzes und des H-Theorems in der neuen Mechanik.
Z. Physik \textbf{57}, 30–70 (1929).



%\cite{Page:1993wv}
\bibitem{Page:1993wv}
D.~N.~Page,
%``Information in black hole radiation,''
Phys. Rev. Lett. \textbf{71} (1993), 3743-3746
doi:10.1103/PhysRevLett.71.3743
[arXiv:hep-th/9306083 [hep-th]].


%\cite{tHooft:1984kcu}
%\bibitem{tHooft:1984kcu}
G.~'t Hooft,
%``On the Quantum Structure of a Black Hole,''
Nucl. Phys. B \textbf{256} (1985), 727-745
doi:10.1016/0550-3213(85)90418-3

```
