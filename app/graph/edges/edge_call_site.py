from dataclasses import dataclass


@dataclass(frozen=True) # immutable after creation
class EdgeCallSite:
    # Represents one occurrence of a function call
    # Stores information used to estimate how strongly a failure propagates

    line: int | None = None # Stores the source code line where the function is called
    conditional: bool = False  # Indicates whether the call is inside a conditional execution path
    exception_guarded: bool = False # Indicates whether the call is inside a try block with exception handlers
