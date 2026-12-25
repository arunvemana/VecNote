# VecNote
A simple command-line note-taking app with local-llm feature to generate a context, so it be easliy searchable even input is small  powerby smollm -135m or custom slm model.

## Prerequisities
* python : >=3.12
* UV: as Package/project manager
* Ineternet connection: First run only to download hte smollm-135m model

## Getting started
1. Install dependencies adn sync the virtual environments.
> uv sync
Because `pyproject.toml` uses `[tool.uv] package = true` , `uv` installs `VecNote` in editable mode. Any edits you make inside `src/VecNote/` take effect immediately with out needing to reinstall

## How to run
Use `uv run vecnote` to access the CLI commands.

**View help***
> uv run vecnote --help

1. Create a Note
Creates a new timestamped Markdown file(YYYYMMDDHHMMSS.md) in the current directory and saves it's path as the last created note.
> uv run vecnote note create
2. Edit a Note
Opens the last created note in your configured text editor.
> uv run vecnote note edit
or specify a particular note path
> uv run vecnote note edit --path path/to/note.md

