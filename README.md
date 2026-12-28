# Big Mamba manuscript

Merge the paper and .github directories into the root of the existing Big Mamba checkout. Preserve the other workflows. The hidden file .github/workflows/joss-paper.yml must be included. The manuscript is paper/paper.md and its bibliography is paper/paper.bib. The local preview.pdf is provided for reading only.

From the repository root, review the changes before committing.

```sh
git add paper .github/workflows/joss-paper.yml
git diff --cached --stat
git commit -m "Add JOSS manuscript and reproducible expression comparison"
git push
```

Open Actions → JOSS paper. Check both jobs and download JOSS-draft to inspect the official draft, especially code, citations and table. A manual run is available on the default branch. Use the branch containing the merged files in the submission form.

## Repeat the experiment

In paper/validation with a clean Python 3.12 virtual environment run

```sh
python -m pip install --only-binary=:all: --require-hashes -r requirements.txt
python -I check.py > actual.txt
diff -u results.txt actual.txt
git diff --exit-code -- cases.csv
```

The reference run used CPython 3.12.16. Isolated mode avoids importing the repository checkout in place of the verified 1.0.0 wheel. The script rewrites cases.csv. A same_tree value of 1 indicates equal CPython expression trees. The sign suffix is the one-based operand position. Group plain, left and right together for the unsigned row. Four additional checks are logged separately. Import the expression columns as text in spreadsheet software.

## Before submission

Confirm authorship, affiliation, funding, acknowledgements, disclosure, references and results. Document actual research use and sustained public development. A successful build alone does not establish JOSS eligibility.

[Submission requirements](https://joss.readthedocs.io/en/latest/submitting.html) · [Manuscript instructions](https://joss.readthedocs.io/en/latest/paper.html)
