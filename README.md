# Big Mamba: An inspectable Python transpiler for studying expression grouping in compact syntax

[Sayandeep Dutta](https://orcid.org/0009-0002-9755-5020)  
Department of Computer Science and Engineering, SRM Institute of Science and Technology, Tiruchirappalli, India

[Manuscript](paper.md) · [PDF preview](preview.pdf) · [References](paper.bib) · [Big Mamba on PyPI](https://pypi.org/project/big-mamba/1.0.0/)

## Research question

When does Big Mamba group arithmetic operations differently from Python? Big Mamba translates compact programs into Python source, adding parentheses that make its interpretation visible. For example, Big Mamba reads `-2 ** 2` as `(-2) ** 2`, giving 4. Python reads the same input as `-(2 ** 2)`, giving −4.

## Findings

The study compared the syntax trees of 324 expressions before and after translation with Big Mamba 1.0.0, using CPython 3.12.16 to parse both versions.

| Expression family | Cases | Matching trees | Different trees |
| --- | ---: | ---: | ---: |
| Unsigned expressions | 108 | 108 | 0 |
| Sign on the first operand | 72 | 60 | 12 |
| Sign on the second operand | 72 | 60 | 12 |
| Sign on the third operand | 72 | 72 | 0 |
| **Total** | **324** | **300** | **24** |

All 24 differences occurred when a signed operand was the base of a power. The counts describe how the expressions were grouped. Two different trees can still produce the same numerical value.

## Research materials

The [comparison script](validation/check.py) generates the expressions and checks four additional translations covering swap, increment, a conditional function and a comment. The [case data](validation/cases.csv) record each input, its translation and whether the trees matched. The [run log](validation/results.txt) summarizes the results, and the [dependency file](validation/requirements.txt) identifies the exact package release used.
