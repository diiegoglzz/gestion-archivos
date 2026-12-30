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
1. `argparse` parses the subcvommand and its arguments
2. `cargar()` reads `tareas.json` (or retuns an empty list if it doesn't exist yet).
3. The matching `cmd_*` function runs the logic.
4. `guardar()` writes the updated list back to `tareas_json`

Each task is a JSON onject:

```json
{
   "nombre": "X"
   "completada": false
}
