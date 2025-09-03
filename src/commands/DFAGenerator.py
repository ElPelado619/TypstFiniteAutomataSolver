import json
import os
import argparse
from typing import Dict, List, Tuple, Any

class DFAGenerator:
    def __init__(self, json_file_path: str):
        """Initialize the DFA generator with a JSON file path."""
        self.json_file_path = json_file_path
        self.dfa_data = self._load_dfa_data()
        
    def _load_dfa_data(self) -> Dict[str, Any]:
        """Load DFA data from the JSON file."""
        try:
            with open(self.json_file_path, 'r') as file:
                return json.load(file)
        except FileNotFoundError:
            raise FileNotFoundError(f"DFA JSON file not found: {self.json_file_path}")
        except json.JSONDecodeError:
            raise ValueError(f"Invalid JSON format in file: {self.json_file_path}")
    
    def _simulate_dfa(self, input_string: str) -> List[Tuple[str, str, str]]:
        """
        Simulate DFA execution and return a list of steps.
        Returns: List of tuples (current_state, symbol, next_state)
        """
        steps = []
        current_state = self.dfa_data["startState"]
        
        for symbol in input_string:
            if symbol not in self.dfa_data["alphabet"]:
                raise ValueError(f"Symbol '{symbol}' not in alphabet {self.dfa_data['alphabet']}")
            
            next_state = self.dfa_data["transitions"][current_state][symbol]
            steps.append((current_state, symbol, next_state))
            current_state = next_state
            
        return steps
    
    def _generate_automaton_definition(self) -> str:
        """Generate the automaton definition for Typst."""
        transitions = []
        for state, state_transitions in self.dfa_data["transitions"].items():
            state_def = f"{state}: ("
            trans_list = []
            for symbol, target in state_transitions.items():
                trans_list.append(f'{target}: "{symbol}"')
            state_def += ", ".join(trans_list) + ")"
            transitions.append(state_def)
        
        transitions_str = ",\n      ".join(transitions)
        return f"(\n      {transitions_str},\n    )"
    
    def _generate_string_grid(self, input_string: str, current_step: int, processed_chars: int = 0) -> str:
        """Generate the string grid showing current position."""
        cells = []
        arrows = []
        
        for i, char in enumerate(input_string):
            if i < processed_chars:
                cells.append(f'grid.cell(string.at({i}), fill: green)')
            elif i == current_step:
                cells.append(f'grid.cell(string.at({i}), fill: blue.lighten(80%))')
            else:
                cells.append(f'grid.cell(string.at({i}))')
            
            if i == current_step:
                arrows.append('[⬆]')
            else:
                arrows.append('[]')
        
        cells_str = ',\n      '.join(cells)
        arrows_str = ','.join(arrows)
        return f"""box(stroke: 1pt, inset: 0.2cm,
    grid(
      align: (center + horizon, center + horizon),
      rows: 2,
      columns: string.len(),
      column-gutter: 0.2cm,
      {cells_str},
      {arrows_str}
    ))"""
    
    def _generate_header(self) -> str:
        """Generate the Typst document header."""
        input_string = self.dfa_data["string"]
        automaton_def = self._generate_automaton_definition()
        final_states = '", "'.join(self.dfa_data["acceptStates"])
        
        return f'''#import "@preview/finite:0.5.0": automaton

#import "@preview/slydst:0.1.4": *

#show: slides.with(
  title: "DFA Solver",
  subtitle: none,
  date: none,
  authors: ("Agustín Yornet",),
  layout: "medium",
  ratio: 4 / 3,
  title-color: none,
)

#let string = "{input_string}"
#let lightBlue = blue.lighten(80%)
#let upArrow = text("⬆")

== Introduction
Given the following DFA and the input string $w = \"{input_string}\"$, does the automaton accept or reject the string?
#align(center + horizon)[
  #automaton(
    {automaton_def},
    final: ("{final_states}"),
  )]'''
    
    def _generate_step(self, step_num: int, current_state: str, symbol: str = None, 
                      next_state: str = None, is_initial: bool = False, 
                      is_final: bool = False, input_string: str = None, 
                      symbol_index: int = 0, show_transition: bool = False) -> str:
        """Generate a single step in the Typst document."""
        automaton_def = self._generate_automaton_definition()
        final_states = '", "'.join(self.dfa_data["acceptStates"])
        
        if is_initial:
            title = f"== Step {step_num}\nWe start at the initial state, which is {current_state}."
            style = f"style: ({current_state}: (fill: lightBlue)),"
            string_grid = self._generate_string_grid(input_string, 0)
        elif is_final:
            is_accepted = current_state in self.dfa_data["acceptStates"]
            result = "accepts" if is_accepted else "rejects"
            title = f"== Final Result\nThe automaton {result} the string because we end in state {current_state}."
            if is_accepted:
                style = f"style: ({current_state}: (fill: green)),"
            else:
                style = f"style: ({current_state}: (fill: red)),"
            string_grid = self._generate_string_grid(input_string, len(input_string), len(input_string))
        elif show_transition and symbol and next_state:
            title = f"== Step {step_num}\nWe process the symbol '{symbol}' from state {current_state}."
            style = f"style: ({current_state}-{next_state}: (stroke: blue)),"
            string_grid = self._generate_string_grid(input_string, symbol_index, symbol_index)
        elif next_state:
            title = f"== Step {step_num}\nWe arrive at state {next_state}."
            style = f"style: ({next_state}: (fill: lightBlue)),"
            string_grid = self._generate_string_grid(input_string, symbol_index + 1, symbol_index + 1)
        else:
            title = f"== Step {step_num}\nWe are in state {current_state}."
            style = f"style: ({current_state}: (fill: lightBlue)),"
            string_grid = self._generate_string_grid(input_string, symbol_index)
        
        return f'''{title}
#align(center + horizon)[
  #grid(
    rows: 2,
    grid.cell(
      automaton(
        {automaton_def},
        final: ("{final_states}"),
        {style}
      ),
    ),
    row-gutter: 1cm,
    {string_grid}
  )
]'''
    
    def generate_typst_document(self, output_path: str = None) -> str:
        """Generate the complete Typst document."""
        input_string = self.dfa_data["string"]
        steps = self._simulate_dfa(input_string)
        
        # Generate document
        document_parts = [self._generate_header()]
        
        # Initial step
        document_parts.append(self._generate_step(1, self.dfa_data["startState"], 
                                                is_initial=True, input_string=input_string))
        
        # Process each symbol
        step_num = 2
        for i, (current_state, symbol, next_state) in enumerate(steps):
            # Step showing transition
            document_parts.append(self._generate_step(step_num, current_state, symbol, 
                                                    next_state, input_string=input_string,
                                                    symbol_index=i, show_transition=True))
            step_num += 1
            
            # Step showing arrival at new state
            document_parts.append(self._generate_step(step_num, current_state, symbol, 
                                                    next_state, input_string=input_string,
                                                    symbol_index=i, show_transition=False))
            step_num += 1
        
        # Final result
        final_state = steps[-1][2] if steps else self.dfa_data["startState"]
        document_parts.append(self._generate_step(step_num, final_state, 
                                                is_final=True, input_string=input_string))
        
        full_document = "\n\n".join(document_parts)
        
        # Save to file if output path is provided
        if output_path:
            with open(output_path, 'w') as file:
                file.write(full_document)
            print(f"Typst document generated: {output_path}")
        
        return full_document

    def is_string_accepted(self, input_string: str = None) -> bool:
        """
        Check if a string is accepted by the DFA.
        If no string is provided, uses the string from the JSON file.
        """
        if input_string is None:
            input_string = self.dfa_data["string"]
        
        try:
            steps = self._simulate_dfa(input_string)
            final_state = steps[-1][2] if steps else self.dfa_data["startState"]
            return final_state in self.dfa_data["acceptStates"]
        except ValueError:
            return False

def main():
    """Main function to run the DFA generator."""
    parser = argparse.ArgumentParser(description='Generate Typst document from DFA JSON file')
    parser.add_argument('--input', '-i', 
                       default="/home/agustin/Documentos/FiniteAutomataSolver/data/DFA.json",
                       help='Path to input DFA JSON file')
    parser.add_argument('--output', '-o',
                       default="/home/agustin/Documentos/FiniteAutomataSolver/output/DFA_generated.typ",
                       help='Path to output Typst file')
    
    args = parser.parse_args()
    
    try:
        # Create output directory if it doesn't exist
        os.makedirs(os.path.dirname(args.output), exist_ok=True)
        
        # Generate the document
        generator = DFAGenerator(args.input)
        generator.generate_typst_document(args.output)
        
        print("DFA Typst document generated successfully!")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()