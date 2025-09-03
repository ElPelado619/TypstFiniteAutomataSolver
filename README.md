# Finite Automata Solver

This project provides tools for working with Deterministic Finite Automata (DFA), including a Python script that generates visual step-by-step Typst documents showing DFA execution.

## Project Structure

```
FiniteAutomataSolver/
├── data/
│   └── DFA.json                    # Example DFA definition
├── src/
│   ├── commands/
│   │   └── DFAGenerator.py         # Main Python script
│   └── templates/
│       ├── DFA.json                # Template DFA definition
│       └── DFA.typ                 # Template Typst document (incomplete)
├── output/                         # Generated documents go here
└── resources/
    └── manual.pdf                  # Documentation
```

## DFA JSON Format

The DFA should be defined in JSON format with the following structure:

```json
{
    "type": "DFA",
    "states": ["s0", "s1", "s2"],
    "alphabet": ["a", "b"],
    "transitions": {
        "s0": {
            "a": "s1",
            "b": "s2"
        },
        "s1": {
            "a": "s0",
            "b": "s2"
        },
        "s2": {
            "a": "s1",
            "b": "s0"
        }
    },
    "startState": "s0",
    "acceptStates": ["s0"],
    "string": "aabbaa"
}
```

## Usage

### Basic Usage

Run the DFA generator with default paths:

```bash
python src/commands/DFAGenerator.py
```

This will:
- Read from `data/DFA.json`
- Generate output to `output/DFA_generated.typ`

### Custom Input/Output

Specify custom input and output files:

```bash
python src/commands/DFAGenerator.py --input path/to/your/dfa.json --output path/to/output.typ
```

### Command Line Options

- `--input, -i`: Path to input DFA JSON file
- `--output, -o`: Path to output Typst file
- `--help, -h`: Show help message

## Generated Output

The script generates a complete Typst document that includes:

1. **Introduction slide**: Shows the DFA diagram and input string
2. **Step-by-step execution**: Each symbol processing is broken down into:
   - Transition visualization (showing the edge being taken)
   - State arrival (highlighting the new current state)
3. **Final result**: Shows whether the string is accepted or rejected

The generated document uses the `finite` package for automaton visualization and `slydst` for slide formatting.

## Features

- **Complete DFA simulation**: Processes the input string step by step
- **Visual step tracking**: Shows current position in the input string
- **State highlighting**: Current states and transitions are visually emphasized
- **Accept/reject determination**: Final slide shows the result with appropriate coloring
- **Error handling**: Validates input format and catches common errors

## Requirements

- Python 3.6+
- Typst (for compiling the generated `.typ` files)
- Finite package for Typst (`@preview/finite:0.5.0`)
- Slydst package for Typst (`@preview/slydst:0.1.4`)

## Example

Using the provided example DFA with string "aabbaa":

1. Starts at state s0
2. Processes 'a': s0 → s1
3. Processes 'a': s1 → s0
4. Processes 'b': s0 → s2
5. Processes 'b': s2 → s0
6. Processes 'a': s0 → s1
7. Processes 'a': s1 → s0
8. Final state: s0 (accept state) → **ACCEPTED**
