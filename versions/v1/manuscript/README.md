# Saturation of the partial-transpose rank bound at Schmidt rank two

Haobo Ma and Wenlin Zhang · Creative Commons Attribution 4.0 International (CC BY 4.0)

## Build

Run `tectonic note.tex` (Tectonic 0.17.0) or run `pdflatex note.tex` twice. The bibliography is embedded in `note.tex`.

## Mathematical coverage

Theorem 1 answers Wang and Chen's open problem in § VI, p. 20 of arXiv:2508.18644v1. The pinned `Classification.result` declaration linked in the note proves the concatenation-rank equivalence. The written proof also gives the two rank formulas and, in Corollary 2, a criterion for ordinary rank equality at Schmidt rank two.

Run `python3 verify.py` to check the block rank formula for both orientations of each index from 0 through 5, and four direct-sum examples, by rational elimination. These checks cover only the stated finite cases.

Corollary 3 characterizes preservation for every partner by testing the pair against itself. The script also checks the three matrix-unit examples and the self-pair identity for one right and one left block of indices 1 through 5.
