
import ast
import os
from app.graph.graph_elements import FunctionNode

class ASTParser:
    # Parses Python files and extracts structural information

    def __init__(self):
        pass
    
    
    def parse_file(self, file_path):
        # Open and read the Python file
        try:
            with open(file_path, "r", encoding="utf-8") as file_d:
                source_code = file_d.read()

        except OSError as error:
            print(f"Cannot read file {file_path}: {error}")
            return None

        # Build the abstract syntax tree
        try:
            syntax_tree = ast.parse(source_code, filename=file_path)

        except SyntaxError as error:
            print(f"Invalid Python syntax in {file_path}: {error}")
            return None

        return syntax_tree


    def extract_functions(self, syntax_tree, file_path):
        # Store all discovered functions
        functions = []

        # Visit every node in the syntax tree (ast.walk goes through every node)
        for node in ast.walk(syntax_tree):

            # Check if the current node is a function definition
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):

                # Create a unique identifier for the function: path:name:start line
                function_id = (
                    f"{file_path}:{node.name}:{node.lineno}" 
                )

                # Create a FunctionNode object
                function = FunctionNode(
                    id=function_id,
                    name=node.name,
                    file_path=file_path,
                    start_line=node.lineno,
                    end_line=node.end_lineno
                )

                functions.append(function)

        return functions
