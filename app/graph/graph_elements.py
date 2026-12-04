
class FunctionNode:
    # Represents a Python function or method.
    def __init__(self, id, name, file_path, start_line, end_line):
        self.id = id
        self.name = name
        self.file_path = file_path
        self.start_line = start_line
        self.end_line = end_line


class FileNode:
    # Represents a Python file in the project.
    def __init__(self, id, file_path):
        self.id = id
        self.file_path = file_path


class TestNode:
    # Represents a test function.
    def __init__(self, id, name, file_path, start_line, end_line):
        self.id = id
        self.name = name
        self.file_path = file_path
        self.start_line = start_line
        self.end_line = end_line


class DependencyEdge:
    # Represents a dependency between two graph nodes.
    def __init__(self, source_id, target_id, dependency_type):
        self.source_id = source_id
        self.target_id = target_id
        self.dependency_type = dependency_type
