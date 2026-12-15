# LowkeyLearn notebooks

Practice notebooks for the free [LowkeyLearn](https://lowkeylearn.ai) AI engineering course: one per lesson with
code, one per coding assignment, and one folder per project.

**This repository is generated.** Every file here is built from the course content and replaced on each course
release, so changes made here are overwritten. To report a problem, use the Help page on lowkeylearn.ai.

## Open a notebook

- **In your browser, nothing to install:** use the "Open in workspace" button on any lesson, or go to
  [lab.lowkeylearn.ai](https://lab.lowkeylearn.ai) and start with `START_HERE.ipynb`.
- **On Google Colab** (lessons that need PyTorch or Hugging Face): use the "Open in Colab" button on the lesson.
  The notebook's first cell fetches this repository and installs what it needs.
- **On your own computer:** clone this repository, `pip install jupyterlab numpy pandas scikit-learn matplotlib`,
  then `jupyter lab`.

## What's here

| Path | What it is |
|---|---|
| `START_HERE.ipynb` | How the browser workspace saves, downloads and resets your work |
| `m08/`, `m09/`, ... | One folder per course module: lesson and assignment notebooks |
| `<module>/<project>/` | A project's starter files and its notebook |
| `helpers/` | The course's small helper packages (`lowkey_llm`, `lowkey_track`) |
| `datasets/` | Small datasets the notebooks read |

## Getting graded

Notebooks are for practice. To get graded, paste your code into the assignment or project page on
[lowkeylearn.ai](https://lowkeylearn.ai). The grader's tests are not in this repository.

## Licence

See [LICENSE.md](LICENSE.md): use these notebooks for your own learning; the code you write is yours.
