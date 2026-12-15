from pathlib import Path
from app.analysis.extractor.extractor_base import ExtractorBase


class ExtractorFile(ExtractorBase):
    # Finds Python files in a repository

    def extract(self, source: str) -> list[Path]:
        # Gets the repository path
        repository_path = Path(source)

        # Checks whether the repository directory exists
        if not repository_path.is_dir():
            raise NotADirectoryError(
                f"Repository directory does not exist: {repository_path}"
            )

        # Finds all Python files in the repository
        python_files = list(repository_path.rglob("*.py"))

        return python_files
