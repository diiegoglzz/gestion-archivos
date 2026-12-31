# gestion-archivos

## Overview
`uni-cli` is a small command-line tool to manage university tasks. It lets you add tasks, list them, and mark them as completed from the terminal.

## Motivation
I wanted to build a useful CLI from scratch to practice:
- command-line argument parsing
- file handling (JSON)
- error handling
- modular code organization
In addition to all this I'm also starting to use Vim as my code editor so I'm also using this project to practice my skills in Vim

## How it works
Tasks are stored in a local JSON file (`tareas.json`) in the same directory as the script.

Flow of a command:
1. `argparse` parses the subcommand and its arguments
2. `cargar()` reads `tareas.json` (or returns an empty list if it doesn't exist yet).
3. The matching `cmd_*` function runs the logic.
4. `guardar()` writes the updated list back to `tareas.json`

Each task is a JSON onject:

```json
{
   "nombre": "X",
   "completada": false
}
```

## Implementation
- `argparse` with `add_subparsers` handles `list`, `add` and `complete`.
- `complete` takes a positional `indice` with `type=int`, so `argparse` rejects non-integer input before the logic runs.
- Out-of-range indices are caught with `try/except IndexError` in `cmd_complete`.
- Functions `cmd_list`, `cmd_add`, `cmd_complete` are kept separate.

## Features
- Add tasks: `python command-line.py add "X"`
- List tasks: `python command-line.py list`
- Complete a task: `python command-line.py complete 1`
- Persistent storage in JSON

## How to run
Requirements: Python 3
```bash
python command-line.py list
python command-line.py add "x"
python command-line.py complete 1
```

## Tests
Not implemented yet. Planned with `pytest`.

## What I learned 
- How `argparse` subparsers work and how `dest` names chosen command.
- The difference between positional arguments and optional ones.
- Using `type=int` for validation and `choices` for restricted values.
- Separating parsing from logic.
- Basic file handling with `json` and `encoding="utf-8"`.

## Future improvements
- `--deadline` optional argument for `add`.
- `tasks` command (only pending tasks)
- `delete`command
- Show `[x]`/`[ ]`status in `list`
- Unit tests with `pytest`

