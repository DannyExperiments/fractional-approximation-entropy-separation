# A separation of lower and upper fractional approximation entropy

[![Repository verification](https://github.com/DannyExperiments/fractional-approximation-entropy-separation/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/fractional-approximation-entropy-separation/actions/workflows/verify.yml)
[![Partial Lean check · selected indices](https://github.com/DannyExperiments/fractional-approximation-entropy-separation/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/fractional-approximation-entropy-separation/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/fractional-approximation-entropy-separation/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/fractional-approximation-entropy-separation/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24636599-blue)](https://doi.org/10.5281/zenodo.24636599)

One unitary operator has lower fractional approximation entropy zero for every finite set of observables. For one singleton its upper fractional approximation entropy is infinite. Both statements hold at every exponent between zero and one.

[Read the proof](proof/PROOF.md) · [PDF](paper/main.pdf) · [Independent audit](audits/entropy-prior.md)

![Alternating fair-bit and zero-bit blocks give orthogonal orbit vectors and low-dimensional approximants at different horizons.](figures/guide.gif)

The question follows Definition 3.2.21 in Julian Hölz’s 2026 dissertation. The definition uses general unitary operators and strict approximation tolerances. [Original question, printed p. 91](https://elekpub.bib.uni-wuppertal.de/ubwhs/download/pdf/8293069#page=97)

The guide projects three unit circles along an orbit-time axis. In the even block it shows nearby phases for one fixed prefix. In the odd block it shows the phase factors for an illustrative eight-point discrete Fourier transform. Actual block endpoints satisfy the growth law in the proof. The arithmetic diagnostic checks the finite DFT indexing underlying the orthogonality argument.

**Status.** The proof has an independent mathematical review.

The local Lean check covers the selected-time bound and residue injectivity. [Formalization scope](formalization/README.md)

[AI contributions](AI_DISCLOSURE.md)

Internally reviewed, not peer reviewed.
