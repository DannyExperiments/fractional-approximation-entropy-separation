# Partial Lean verification

Lean 4.30.0 checks two arithmetic lemmas. The first bounds each selected time by the power-of-two horizon. The second shows that two distinct representative indices in the permitted range have distinct residues.

~~~sh
cd formalization
lean -DwarningAsError=true Index.lean
~~~

Compare the printed dependencies against the receipt in the parent directory. Both lemmas depend on propext. The analytic proof, including the Fourier cancellation, Bessel bound and two asymptotic limits, is in the manuscript.
