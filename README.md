# PC-11399 · Ordering periodic-orbit fluxes on the Farey tree

[Proof](submission/proof.pdf) · [Source](submission/proof.md) · [Independent arguments and log](log.md) · [Check output](check_output.txt)

A smooth time-periodic Hamiltonian gives the ordering on a Farey tree with exponentially many positive-flux nodes per level. A different analytic family has violations at arbitrarily deep levels. These use one fixed zero-flux parent. The development log gives a second analytic counterexample and an independent calculation of the smooth example's central orbits.

## Checks

Run with assertions enabled. The reference environment used Python 3.12.3 and mpmath 1.3.0.

~~~sh
python3 -I submission/check.py
python3 -I submission/replay.py
~~~

The first script checks the tree and finite bounds with rational arithmetic. The second checks the pinned variational equations and periodic Hessians at high precision. Neither is needed for the proof.

To regenerate the PDF, use Pandoc and pdfLaTeX.

~~~sh
cd submission
pandoc proof.md -s --number-sections -V geometry:margin=0.8in -V fontsize=11pt -V fontfamily=amsfonts -V colorlinks=true -o proof.tex
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
~~~

[Selected timestamped operations](trace/actions.jsonl) document the development and verification steps. This is a partial action log.
