# Portfolio site

Project pages for Mislav Jelić, built from Markdown by the static site generator in `src/`.
The generator is the one from the `static_site_generator` repository with one addition:
layout containers (`::: name` ... `:::`), in `src/markdownparser.py`, with tests in
`src/tests/test_containers.py`. The template, stylesheet and content are new.

## Build and preview

```
bash main.sh        # builds into docs/ and serves it at http://localhost:8888
bash build.sh       # build only
bash test.sh        # the generator's unit tests
```

The site is built with the base path `./`, so every link is relative. It works from a
domain root, from a GitHub Pages project folder, or opened straight from disk.
For that to hold, all pages stay at the top level of `content/` (no subfolders).

## Publishing on GitHub Pages

Push this folder to a repository, then in the repository settings choose
Pages, "Deploy from a branch", branch `main`, folder `/docs`.

## Adding or editing a project

- Home page entries are in `content/index.md`: a `##` heading, an italic line for the
  kind of project and its stack, a paragraph, and an optional link.
- A longer write-up is a new file such as `content/my-project.md`, linked as
  `/my-project.html`.
- Layout comes from containers. A line `::: name` opens one and a line `:::` closes it;
  everything between is wrapped in `<div class="name">`. They can be nested. A word
  starting with `#` becomes the id: `::: project #chess` gives
  `<div class="project" id="chess">`, which links such as `/index.html#chess` jump to. The ones the
  stylesheet knows: `hero`, `stage` (dark picture panel, with `curves`, `shots`,
  `shots three`, `figure`, `figure wide` or `pair`), `project` (two columns: a `text`
  container and a `stage`; `project` puts the picture on the right, add `flip` to put it on the left), `trio` with three
  `item` containers (`trio duo` for two), `small` (a `lead` and a `list` of `item`s), and `next` for the links that end a
  project page.
- The projects drawer and the contact window are in `template.html`, so they appear on
  every page. Add a new project to the drawer's list there. The LinkedIn line is
  commented out in the contact window; put the profile address in and uncomment it.
- Images go in `static/images/` and are referenced as `/images/name.png`.
  An italic paragraph straight after an image is styled as its caption.

Things the parser needs you to avoid in content:

- Underscores in ordinary text, link addresses and image file names. A pair of them is
  read as italics. Use hyphens in file names.
- The characters `<` and `>` in text. They are not escaped.
- Indented code inside code blocks. Indentation is flattened.

## The drawn figures

`tools/make_figures.py` redraws the five small plots on the home page from the thesis
datasets (needs numpy and matplotlib):

```
python3 tools/make_figures.py path/to/implicit-sr/data/synthetic static/images
```

`tools/make_snake_diagram.py` draws the snake vision diagram:

```
python3 tools/make_snake_diagram.py static/images/snake-vision.svg
```

`tools/make_plots.py` redraws the two thesis result plots, and `tools/make_thesis_chart.py`
draws the bachelor's thesis chart from its results table:

```
python3 tools/make_plots.py path/to/implicit-sr/data static/images
python3 tools/make_thesis_chart.py static/images/chart-log-generations.svg
```
