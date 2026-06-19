# runtime.py
# Shared exception types used across the lexer, parser, interpreter,
# compiler, and VM.

class KoalaRuntimeError(Exception):
    """Raised for errors that occur while executing KoalaCode (interpreted or compiled)."""
    pass

class KoalaCompileError(Exception):
    """Raised when KoalaCode source cannot be compiled to bytecode."""
    pass

class ReturnException(Exception):
    """Internal control-flow signal used to unwind out of a function call on `return`."""
    def __init__(self, value):
        self.value = value
