# Python Common Core — 1337 / 42 Network

A collection of Python exercises completed during the 42 Common Core curriculum. The modules focus on different language features and engineering practices; this is a learning repository, not a production package.

## Repository map

| Module | Exercises |
| --- | --- |
| 00 | Basic functions, variables, control flow, recursion and input handling |
| 01 | Classes, constructors, inheritance and encapsulation |
| 02 | Exceptions, custom errors and cleanup |
| 03 | Collections, comprehensions, generators and data processing |
| 04 | File I/O, stream management and exception handling |
| 07 | Abstract classes, interfaces, composition and game strategies |
| 08 | Environments, dependency management and configuration |
| 09 | Pydantic models and input validation |
| 10 | Lambda expressions, map/filter and aggregation |

## Running an exercise

From the repository root with Python 3.10 or newer:

```sh
python3 Module10/ex0/lambda_spells.py
```

Module09 uses Pydantic. Install exercise-specific dependencies in an isolated
virtual environment. To run Module08's dependency and chart demo without an
external HTTP request:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r Module08/ex01/requirements.txt
MPLBACKEND=Agg python Module08/ex01/loading.py --offline
```

The demo writes `matrix_analysis.png` to the current working directory.

## Verification

Run `python3 -m unittest discover -s tests` for the Module10 lambda exercises.
Other exercises contain their own example entry points where provided. The repository does not claim complete automated coverage; run each exercise independently against its subject requirements.

