---
title: 'Big Mamba: An inspectable Python transpiler for studying expression grouping in compact syntax'
tags:
  - Python
  - programming languages
  - differential testing
  - computer science education
authors:
  - name: Sayandeep Dutta
    orcid: 0009-0002-9755-5020
    corresponding: true
    affiliation: 1
affiliations:
  - name: Department of Computer Science and Engineering, SRM Institute of Science and Technology, Tiruchirappalli, India
    index: 1
date: 28 December 2026
bibliography: paper.bib
---

# Summary

Big Mamba [@mamba] translates programs written in a compact notation into Python code that people can read before running it. Researchers and instructors can use the two versions side by side to examine how a change in notation affects a calculation.

Consider the instruction to square a negative number. Squaring negative two gives four, but squaring two and then applying a minus sign gives negative four. When a programmer writes `-2 ** 2`, Big Mamba chooses the first interpretation and Python chooses the second. The parentheses in the translated program show which operation comes first. A comparison of 324 expressions identifies where the two languages agree and where a sign changes the grouping.

# Statement of need

Researchers studying programming notation need to distinguish a difference in spelling from a difference in computation. Consider two versions of a small numerical exercise. One replaces a keyword with a symbol. The other also changes the binding of a sign. If the researcher compares only output values, an odd integer exponent may conceal the second change. A test that compares syntax trees can detect that change without choosing any numerical inputs.

This distinction matters when preparing stimuli for experiments on programming syntax [@smith]. An instructor might want pairs of programs with identical operations for a reading task, then deliberately introduce a grouping difference for a debugging task. Big Mamba provides a source representation for each side of that comparison. The experiment below tests the construction of such pairs. It does not measure reading time, typing speed or learning outcomes.

# State of the field

Python's `ast` module exposes the structure of valid Python programs [@ast]. It cannot directly parse Big Mamba statements such as `n++`. Hy [@hy] provides an alternative Python-hosted language with Lisp syntax. Its prefix notation specifies grouping directly, removing the particular ambiguity that a study of infix precedence needs to preserve.

A separate front end lets an experiment vary the grammar of infix expressions while keeping the target parser fixed. Extending a Python tree visitor alone would start after Python had already resolved precedence. A textual substitution pass could expand keywords but would need additional parsing logic to distinguish operators from comments and to recover nested groups. The cost of maintaining a separate grammar is that apparently familiar expressions can acquire different meanings as the two languages evolve.

# Software design

The lexer records token positions and signals changes in indentation. The parser consumes these tokens recursively. At the statement level, a function body becomes a block of statements. At the expression level, separate routines implement addition, multiplication, exponentiation and unary operations. The transpiler walks the resulting nodes and accumulates lines of Python, maintaining an indentation depth for nested blocks.

For example, the following two functions form a checked pair. The first is Big Mamba input. The second is the Python emitted by version 1.0.0 with its runtime preamble disabled.

```
fn f(x):
    ? x < 0:
        ret -x
    ret x
```

```python
def f(x):
    if (x < 0):
        return (-x)
    return x
```

The emitter also converts `a <> b` into simultaneous assignment and `n++` into augmented assignment. For the simple names tested here, the former evaluates both right-hand values before rebinding either name. The latter uses Python's augmented assignment protocol. These translations illustrate why the target statement type matters even when examples with integer operands produce the expected values.

The parser consumes repeated additive operators in a loop, folding each new operation into the left operand. For powers it instead calls the power routine recursively on the right. Thus `a ** b ** c` groups to the right. The left operand comes from the unary routine, which has already combined any leading sign with its operand. Explicit parentheses in the emitted text preserve that choice when Python parses the output. Python itself binds exponentiation more tightly than a sign on its left [@expr].

# Research impact statement

The accompanying experiment (`validation/check.py`) adapts differential testing [@diff] to source translation. It uses CPython 3.12.16 and the Big Mamba 1.0.0 wheel. For each ordered pair of operators drawn from `+`, `-`, `*`, `/`, `%` and `**`, the generator places the operators between the names `a`, `b` and `c`. It constructs three unsigned forms per pair, leaving the expression ungrouped or explicitly grouping the left or right operation. A second series places one unary plus or minus before one of the three operands in the ungrouped form.

For each input, the script parses both the original expression and the emitted Python in expression mode. It compares the serialized Python trees without source locations. This removes whitespace and redundant parentheses while retaining operand order and operator types. Disabling the runtime preamble keeps imports and helper definitions outside the comparison. No generated program needs to run.

Table: Structural agreement with CPython by expression family. Each signed row includes both signs.

| Expression family | Cases | Equal trees | Different trees |
|:------------------|------:|------------:|----------------:|
| Unsigned, all grouping forms | 108 | 108 | 0 |
| Sign on first operand | 72 | 60 | 12 |
| Sign on second operand | 72 | 60 | 12 |
| Sign on third operand | 72 | 72 | 0 |
| Total | 324 | 300 | 24 |

Every difference occurred when the signed operand was immediately followed by exponentiation. Fixing that operator leaves six choices for the other operator, two possible sign positions and two signs. Their product accounts for all 24 differences. For example, Big Mamba emits `(((-a) ** b) + c)` for `-a ** b + c`. With inputs two, two and one, the emitted expression yields five while the Python reading yields negative three. Writing `-(a ** b) + c` makes the intended outer negation explicit.

The script also checks four translations against hand-written Python targets, separately from the table. These cover the function above, increment, swap and a comment. Big Mamba treats `//` as a comment delimiter, so `a // b` emits only `a`. Including Python floor division in the common operator set would therefore confound tokenization with precedence.

The resulting cases provide a regression baseline for grammar revisions and a way to select matched examples for teaching. The counts describe this finite grammar fragment. They cannot establish equivalence for calls with side effects, overloaded operators or arbitrary programs. A structural difference can also leave a numerical value unchanged. The study makes no claims about classroom outcomes or external adoption.

# AI usage disclosure

OpenAI ChatGPT drafted the manuscript, generated the comparison script and build workflow, and assisted with source inspection. The script was run against the released wheel after checking its SHA-256 digest against PyPI metadata. The observed grouping differences were traced to the parser and emitter. The author reports no generative AI use in the development of Big Mamba or its documentation.

# Acknowledgements

The author thanks the Python community for maintaining the open-source interpreter and syntax tree tools used in the comparison.

# References
