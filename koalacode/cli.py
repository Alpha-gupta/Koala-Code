# koalacode/cli.py
"""Command-line entry point for KoalaCode.

Two ways to run a program, both produce identical output:

  koalacode file.ko              tree-walking interpreter (default)
  koalacode --compile file.ko    bytecode compiler + stack-based VM

The interpreter walks the AST directly. The compiler instead turns the
AST into a flat list of bytecode instructions (PUSH_CONST, BINARY_OP,
JUMP_IF_FALSE, CALL_FUNC, ...) which the VM then executes. Same language,
two different execution strategies — useful for comparing how an
AST-walker and a bytecode VM each implement the same semantics.
"""
import argparse
import sys

from .lexer import tokenize
from .parser import Parser
from .interpreter import Interpreter
from .compiler import Compiler
from .vm import VM
from .runtime import KoalaRuntimeError, KoalaCompileError


def run_interpreted(code, interp):
    """Tokenize, parse, and directly evaluate KoalaCode source via the AST interpreter."""
    try:
        tokens = tokenize(code)
        ast = Parser(tokens).parse()
        return interp.eval(ast)
    except (KoalaRuntimeError, KoalaCompileError) as e:
        print("Runtime Error:", e)
    except Exception as e:
        print("Internal Error:", e)


def run_compiled(code, vm):
    """Tokenize, parse, compile to bytecode, then execute on the given VM.

    The VM is passed in (rather than created fresh each call) so that
    variables and functions persist across multiple calls — this matters
    for the REPL, where each line is compiled and run separately but
    should still share state with previous lines.
    """
    try:
        tokens = tokenize(code)
        ast = Parser(tokens).parse()
        compiler = Compiler()
        compiler.compile(ast)
        vm.funcs.update(compiler.funcs)
        vm.run(compiler.bytecode)
    except (KoalaRuntimeError, KoalaCompileError) as e:
        print("Runtime Error:", e)
    except Exception as e:
        print("Internal Error:", e)


def parse_args(argv):
    parser = argparse.ArgumentParser(
        prog="koalacode",
        description="Run KoalaCode (.ko) programs, interpreted or compiled.",
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="Path to a .ko source file. Omit to start the REPL.",
    )
    parser.add_argument(
        "-c", "--compile",
        action="store_true",
        help="Compile to bytecode and run on the VM instead of the tree-walking interpreter.",
    )
    return parser.parse_args(argv)


def main():
    args = parse_args(sys.argv[1:])

    # Run from file
    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            code = f.read()
        if args.compile:
            run_compiled(code, VM())
        else:
            run_interpreted(code, Interpreter())
        return

    # REPL mode
    mode = "compiled" if args.compile else "interpreted"
    print(f"KoalaCode REPL ({mode}). End with ';' or '}}'. Ctrl-C to exit.")
    interp = Interpreter()
    vm = VM()
    buf = ""
    while True:
        try:
            line = input("koalacode>>> ")
        except (KeyboardInterrupt, EOFError):
            print("\nExiting KoalaCode.")
            break

        buf += line + "\n"
        if line.strip().endswith(";") or line.strip().endswith("}"):
            if args.compile:
                run_compiled(buf, vm)
            else:
                run_interpreted(buf, interp)
            buf = ""
