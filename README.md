# Evaluator

A basic TUI (bare text only) local program for fully testing competitive programming problems' solutions written in C++ (experimental) and Python.

It is mainly designed for Croatian competitions, but it can be used for testing other problems.

## Available translators

- G++ 8.5.0 (experimental)
- Python 3.7.3

## Limitations

- only classic STDIN and STDOUT
- you need to provide test inputs and outputs
- Windows only
- does not support dummy tests (tests available in the problem statement), so those need to be tested separately
- it does not track time so if your solution halts Evaluator would not kill it nor execution time will be displayed
- there are some known bugs in input, for example, if you input non-existent path or input a word instead of number (or too big/small number) Evaluator will crash at some point in execution (or immediately)
- if you run a malware as your solution Evaluator would not stop it from running so solutions that you run are YOUR responsibility
- zip files are not supported

## How to run it

PyInstaller binaries are coming soon (some code preparations need to be done before that), and until then it should work on Python 3.7+ (and potentially even older Python 3 versions), but it is only tested on Python 3.13.14. However, it is recommended the newest stable release (with a week delay if unexpected bug happens). It will not run on Python 2.

For the program to work properly it is required to clone the whole repository. The main script is [evaluator.py](evaluator.py).

Run it by double-clicking the file or running it from the directory where the repository is cloned, because relative paths will not work.

## Test separation

- separated as Infokup (it does not need to be exactly as Infokup, but it needs to meet these prerequisites):
  - tests separated to different files
  - each file is one input/output
  - each files' name needs to contain test number and in/input or out/output keyword
  - directory with tests must not contain anything besides tests
- inputs and outputs can be separated into different directories, but it does not account for optimisation of finding tests from files so the keywords are still necessary

## Development plan

Evaluator is in very early pre-alpha stage so there can be some fundamental refactorings and architecture changes.

### Expected order of more important and urgent changes:

1. dummy support
2. time measurement and killing halting programs
3. input bugs
4. relative bugs and PyInstaller preparation
5. HONI support
6. big architecture revamp and refactor
7. porting to Docker
8. memory measurement

**Other expected changes in no particular order:** adding CLI interface, interactive TUI and GUI, CSES support, tokenisation for processing test file names, graph algorithm for choosing appropriate files, more translators and custom translators, limiting what instructions the solution can do, metadata support, test database
