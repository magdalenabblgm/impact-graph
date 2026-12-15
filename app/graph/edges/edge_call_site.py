
class EdgeCallSite:
    # Represents one occurrence of a function call
    # Stores information used to estimate how strongly a failure propagates

    def __init__(
        self,
        line: int | None = None,
        conditional: bool = False,
        exception_guarded: bool = False
    ) -> None:
        # Stores the source code line where the function is called
        self._line = line

        # Stores whether the call is inside a conditional execution path
        self._conditional = conditional

        # Stores whether the call is protected by exception handlers
        self._exception_guarded = exception_guarded

    @property
    def line(self) -> int | None:
        # Returns the source code line
        return self._line

    @property
    def conditional(self) -> bool:
        # Returns whether the call is inside a conditional block
        return self._conditional

    @property
    def exception_guarded(self) -> bool:
        # Returns whether the call is protected by exception handlers
        return self._exception_guarded
