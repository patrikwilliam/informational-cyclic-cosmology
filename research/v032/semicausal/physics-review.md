# Physics, Resources, and Literature

10 November 2026. Separate bounded AI source/protocol review with parent
integration. Not external human peer review or experimental validation.

## Physical Protection and Its Scope

Unlike the failed common-mode cascade, this proposal excludes a return path
rather than cancelling one transition's target dependence. In a genuinely
one-way dilation, each fresh field segment interacts upstream, then downstream,
and never returns. Local first-output records and their temporal/reference
correlations are protected from downstream trace-preserving interventions.

The downstream target must not affect the incoming baths, upstream preparation,
directional device or stopping/selection rule. Every reservoir connection must
respect the claimed causal ordering. A master equation's one-time marginal
identity alone does not specify which optical port constitutes the first output.
The final shared bus after B is not protected and is not a duplicate of an
untouched upstream quantum field.

The capture jumps and qutrit erasure law make storage explicit at the effective
level. They do not derive finite detector response, microscopic absorption,
initialization work, thermal detailed balance or terminal readout. Time-independent
coefficients do not make those resources free. With nonzero erasure, source
enabling may occur without a readable first mark; that branch is retained.

The mathematical closure survives local downstream changes, but a large physical
change may invalidate the Markov/bandwidth assumptions behind that generator.
Reverse propagation or a return loop invalidates exact protection. Finite
bandwidth alone is not a proof of reverse influence if a genuinely one-way
microscopic dilation is independently available.

## Primary Sources Checked

- [Gardiner, PRL 70, 2269 (1993)](https://doi.org/10.1103/PhysRevLett.70.2269):
  original source-output cascade construction. Publisher abstract checked;
  full text was access-blocked, so no detailed proof claim rests on that access.
- [Pichler et al., arXiv:1411.2963v2](https://arxiv.org/html/1411.2963v2), Sections
  II.2.2, IV.1 and Appendix A: the strictly cascaded limit has zero reverse
  coupling. Closed upstream dynamics follows in its Born-Markov,
  negligible-retardation model. Polarization-selective directional coupling
  supplies physical motivation, not a guarantee of exact isolation in our device.
- [Metelmann and Clerk, arXiv:1502.07274v2](https://arxiv.org/html/1502.07274v2),
  Section III.1.2 and Appendix A: matching coherent and dissipative couplings
  can produce directionality. Finite auxiliary-reservoir bandwidth reintroduces
  reverse transmission in their construction. Controlled phases, ports and
  possible pumps are resources, not consequences of writing a Lindbladian.
- [Combes, Kerckhoff and Sarovar, arXiv:1611.00375v2](https://arxiv.org/html/1611.00375v2),
  Section V.2, Eq. (85), and Sections VII.5/VII.10: the series product supplies
  the cascade Hamiltonian used here. Reverse paths and propagation delays need
  additional modeling rather than silent omission.

## Recent Discretization Bridge

[Bouten and Gough, arXiv:2608.16608v3](https://arxiv.org/html/2608.16608v3),
Theorem 2, gives strong convergence uniformly on compact time intervals under
its hypotheses. Section 6 specifies ordered interactions, shifts and noise
register permutations; it does not derive a material clock. Connected-line
conditions include positive commensurate delays, requiring care before using an
instantaneous-cascade reduction.

Our applicability inference: this is a potential discretization tool, not an
autonomy solution or a supplied error budget. Strong convergence does not
automatically give a uniform diamond bound over arbitrary field inputs. A fixed
finite input space and fixed bath/readout permit an additional restriction
argument, but not a numerical error rate without further work. Infinite-time
completion archives also require tail control. No such discretization was run.

## Disposition

Keep the result as a conditional cascaded-Markov capture model. Before physical
promotion, specify one implementation and bound its deviations from whole-channel
semicausality and from the assumed capture/readout instrument. Neither a larger
finite matrix nor a new clock by itself fills that gap. No ICC algebra selector,
cosmological transition, entropy reset or release update is established.
