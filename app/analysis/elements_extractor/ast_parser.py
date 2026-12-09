
import ast


class ASTParser:
    # Parses Python source code and creates an AST

    def parse_file(self, file_path):
        # Open and read the Python file
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                source_code = file.read()

        except OSError as error:
            print(f"Cannot read file {file_path}: {error}")
            return None

        # Build the abstract syntax tree
        return self.parse_source(source_code, file_path)

    def parse_source(self, source_code, file_path):
        # Parse the source code into an AST
        try:
            syntax_tree = ast.parse(
                source_code,
                filename=str(file_path)
            )

        except SyntaxError as error:
            print(f"Invalid Python syntax in {file_path}: {error}")
            return None

        return syntax_tree
