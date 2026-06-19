from koalacode.lexer import tokenize
from koalacode.parser import Parser
from koalacode.interpreter import Interpreter
from koalacode.compiler import Compiler
from koalacode.vm import VM
import io
import contextlib
import traceback


def run_koala_code(code: str, mode: str = "interpret") -> str:
    """Run KoalaCode source and return captured stdout (or an error message).

    mode: "interpret" (default) walks the AST directly.
          "compile" compiles to bytecode and runs it on the VM.
    Both should produce identical output for the same program.
    """
    output_stream = io.StringIO()

    try:
        with contextlib.redirect_stdout(output_stream):

            tokens = tokenize(code)

            parser = Parser(tokens)
            tree = parser.parse()

            if tree is None:
                return "No code to run."

            if mode == "compile":
                compiler = Compiler()
                compiler.compile(tree)
                vm = VM(compiler.funcs)
                vm.run(compiler.bytecode)
            else:
                interpreter = Interpreter()
                interpreter.eval(tree)

    except Exception as e:
        return f"Error: {str(e)}\n{traceback.format_exc(limit=1)}"

    captured = output_stream.getvalue().strip()
    return captured if captured else "No output"

