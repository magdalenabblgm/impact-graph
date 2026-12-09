class ExtractorsSummary:
    # Stores the information extracted from the repository

    def __init__(
        self,
        files=None,
        functions=None,
        imports=None,
        calls=None,
        tests=None,
        file_hashes=None
    ):
        # Store all discovered files
        self.files = files if files is not None else []

        # Store all extracted functions
        self.functions = functions if functions is not None else []

        # Store all extracted imports
        self.imports = imports if imports is not None else []

        # Store all extracted function calls
        self.calls = calls if calls is not None else []

        # Store all discovered test functions
        self.tests = tests if tests is not None else []

        # Store the hashes of all processed files
        self.file_hashes = (
            file_hashes if file_hashes is not None else {}
        )
