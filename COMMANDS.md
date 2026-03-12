# List of Frequently Used Commands

## push

```shell
git push
git push --tags
```

## tag

Show tags

```shell
git tag -n
```

Create tag

```shell
git tag -a v0.1.2 -m "v0.1.2: Refactor methods for path and to_csv"
```

## pre-commmit

```shell
pre-commit run --all-files
pre-commit run
```

## remove file from git

```shell
git rm PATH
```

## install all extras

```shell
pip install osqp scipy matplotlib pytest pytest-cov
```

## jupyterlab run example

To run `jupyterlab`,

```shell
jupyter lab
```

To run classic `jupyter` notebook,

```shell
jupyter notebook notebooks/learning_unit_commitment_step_by_step.ipynb
```

> **Note**
>
> You might want to use classic jupyter notebook to open notebook as presentation using `rise`.

## jupytext update notebooks

```shell
jupytext --set-formats notebooks//ipynb,scripts//py:percent .\notebooks\\*.ipynb
jupytext --sync .\notebooks\\*.ipynb
```

## nbconvert

To pdf,

```shell
jupyter nbconvert --to pdf PATH
```

<!--
jupyter nbconvert --to pdf notebooks/learning_unit_commitment_step_by_step_simpler.ipynb
jupyter nbconvert --to pdf notebooks/learning_unit_commitment_step_by_step.ipynb
-->

To slide,

```shell
jupyter nbconvert --to slides --post serve PATH
```

To convert the slide to pdf, replace the `#` after the `the_notebook.slides.html` in the browser URL with `?print-pdf` so that the url looks most likely like `http://127.0.0.1:8000/the_notebook.slides.html?print-pdf`.

To HTML slide,

```shell
jupyter nbconvert --to slides PATH
```

To, latex,

```shell
jupyter nbconvert --to latex PATH
```

From latex to pdf,

```shell
pdflatex.exe --synctex=1 --interaction=batchmode "PATH"
```

To see logs when rendering latex,

```shell
pdflatex.exe --synctex=1 --interaction=nonstopmode "PATH"
```

## pandoc readme to pdf

```shell
pandoc README.md -o README.pdf
pandoc README_SSH.md -o README_SSH.pdf
pandoc README_MANAGING_MULTIPLE_PYTHON_INSTALLATION.md -o README_MANAGING_MULTIPLE_PYTHON_INSTALLATION.pdf
pandoc README_INSTAL_CPLEX_IBM.md -o README_INSTAL_CPLEX_IBM.pdf
```

## list files

```python
import glob

for i in glob.glob('scripts/*.py'):
    print(i)
```

## test

```shell
pytest -rA -c pyproject.toml --cov-report term --cov=epslab
pytest --lf -rA -c pyproject.toml --cov-report term --cov=epslab

pytest -n auto -rA -c pyproject.toml --cov-report term --cov=epslab
pytest -n auto --lf -rA -c pyproject.toml --cov-report term --cov=epslab

pytest --lf -rA -c pyproject.toml --cov-report term --cov=epslab --runbig
pytest -n auto --lf -rA -c pyproject.toml --cov-report term --cov=epslab --runbig

pytest -n auto --lf -rA -c pyproject.toml --cov-report term --cov=epslab --nbmake
pytest -n auto --lf -rA -c pyproject.toml --cov-report term --cov=epslab --nbmake --runbig
```

## nb-clean (temporarily deprecated)

```python
import glob
import os

nbs = glob.glob('notebooks/*.ipynb')
for nb in nbs:
    os.system(f"nb-clean clean -o -M {nb}")
```

```json
{
    "NbDiff": {
        "Ignore": {
            "/metadata": true,
            "/cells/execution_count": true,
            "/cells/id": true,
            "/metadata/id": true,
            "/cells/*/metadata": true,
            "/cells/*/execution_count": true
          }
    }
}
```

## env

```shell
py -m venv env
```

```shell
source env/bin/activate
```
