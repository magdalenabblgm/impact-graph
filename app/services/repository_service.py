
import re
import shutil
from pathlib import Path

import docker
from docker.errors import ContainerError, DockerException, ImageNotFound


class RepositoryService:
    # Handles Git repository operations through Docker

    def __init__(self, repositories_directory):
        # Store the directory where repositories will be cloned
        self.repositories_directory = Path(
            repositories_directory
        ).resolve()

        # Store the Docker image that contains Git
        self.docker_image = "alpine/git:latest"

        # Define the directory inside the Docker container
        self.container_repositories_directory = "/repositories"

        # Connect to the Docker daemon
        self.docker_client = docker.from_env()

        # Create the repositories directory if it does not exist
        self.repositories_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    def clone_repository(self, repository_url, repository_name):
        # Validate the repository name
        self._validate_repository_name(repository_name)

        # Check whether the repository URL is provided
        if not repository_url or not repository_url.strip():
            raise ValueError("Repository URL cannot be empty")

        # Build the local path for the repository
        repository_path = (
            self.repositories_directory / repository_name
        )

        # Check if the repository directory already exists
        if repository_path.exists():
            raise FileExistsError(
                f"Repository already exists: {repository_path}"
            )

        # Build the path used inside the Docker container
        container_repository_path = (
            f"{self.container_repositories_directory}/"
            f"{repository_name}"
        )

        try:
            # Make sure the required Docker image is available
            self._ensure_docker_image()

            # Clone the repository inside a temporary Docker container
            self.docker_client.containers.run( # docker run
                image=self.docker_image,
                command=[
                    "clone",
                    "--",
                    repository_url,
                    container_repository_path
                ],
                volumes={ # -v
                    str(self.repositories_directory): {
                        "bind": self.container_repositories_directory,
                        "mode": "rw"
                    }
                },
                working_dir=self.container_repositories_directory,
                remove=True, # --rm
                stdout=True,
                stderr=True
            )

        except ContainerError as error:
            # Remove incomplete repository files if cloning failed
            self._remove_repository_directory(repository_path)

            # Get the error output from Git
            error_output = error.stderr

            if isinstance(error_output, bytes):
                error_output = error_output.decode(
                    "utf-8",
                    errors="replace"
                )

            raise RuntimeError(
                f"Failed to clone repository: {error_output}"
            ) from error

        except DockerException as error:
            # Remove incomplete repository files if Docker failed
            self._remove_repository_directory(repository_path)

            raise RuntimeError(
                f"Docker operation failed: {error}"
            ) from error

        return repository_path

    def get_repository_path(self, repository_name):
        # Build the local path for the repository
        repository_path = (
            self.repositories_directory / repository_name
        )

        # Check if the repository exists
        if not repository_path.is_dir():
            raise FileNotFoundError(
                f"Repository not found: {repository_path}"
            )

        return repository_path

    def _ensure_docker_image(self):
        # Check whether the Docker image already exists locally
        try:
            self.docker_client.images.get(self.docker_image)

        except ImageNotFound:
            # Download the image if it is not available locally
            self.docker_client.images.pull(self.docker_image) # docker pull

    def _validate_repository_name(self, repository_name):
        # Allow only simple directory names
        if (
            not repository_name
            or not re.fullmatch(
                r"[A-Za-z0-9._-]+",
                repository_name
            )
            or repository_name in (".", "..")
        ):
            raise ValueError("Invalid repository name")

    def _remove_repository_directory(self, repository_path):
        # Remove incomplete repository files
        if repository_path.exists():
            shutil.rmtree(repository_path)

    def close(self):
        # Close the Docker client connection
        self.docker_client.close()
