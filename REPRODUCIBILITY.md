# Reproducibility

From the candidate root, verify hashes with `shasum -a 256 -c SHA256SUMS.txt` on macOS or `sha256sum --check --strict SHA256SUMS.txt` on Linux. Use Python 3 and its standard library to run the finite diagnostic.

~~~sh
python3 -IB verification/check_indices.py
~~~

Compare the output with [the frozen diagnostic receipt](receipts/index-check.txt). The diagnostic checks finite indexing and residues. The proofs of the infinite limits appear in [the manuscript](proof/PROOF.md).

To compile the manuscript with TeX Live, run this from the paper directory.

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error main.tex
~~~

The PDF workflow pins checkout, the TeX action, and the image digest. The animated guide was drawn locally with Pillow and its replay source is [in figures](figures/draw_guide.py).

The optional partial Lean check uses Lean 4.30.0 with its bundled standard library. [Lean scope and replay](formalization/README.md)
