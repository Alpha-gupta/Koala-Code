# KoalaCode

KoalaCode — a toy programming language, written in Python.

It comes with two ways to run a `.ko` program, both producing the same output:

- **Interpreter** — walks the syntax tree directly.
- **Compiler + VM** — compiles to bytecode first, then runs that bytecode on a small stack-based virtual machine.

A FastAPI backend and a React/Monaco-based web playground are included so KoalaCode can also be run from a browser.

## Install locally

```bash
python -m venv .venv

# Windows:
.venv\Scripts\activate
# mac/linux:
source .venv/bin/activate

pip install --upgrade pip
pip install -e .
```

## Run a program

```bash
# Tree-walking interpreter (default)
koalacode koalacode/examples/test.ko

# Bytecode compiler + VM
koalacode --compile koalacode/examples/test.ko
```

Omit the file argument to start an interactive REPL (works with `--compile` too):

```bash
koalacode
```

## Language quick reference

```koala
nums = [1, 2, 3, 4];
give(nums[2]);          # give() prints a value

x = 5;
this (x > 3) {          # this / otherwise = if / else
    give("greater");
} otherwise {
    give("smaller");
}

i = 0;
iter (i < 3) {          # iter = while
    give(i);
    i = i + 1;
}

func fib(n) {
    this (n <= 1) {
        return n;
    } otherwise {
        return fib(n - 1) + fib(n - 2);
    }
}

give(fib(10));
```

## Project layout

```
koalacode/        Core language package: lexer, parser, interpreter, compiler, VM
backend/          FastAPI server exposing /run for the web playground
frontend/         React + Monaco editor playground (calls the backend)
```

## Run the web playground

```bash
# Terminal 1 - backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload

# Terminal 2 - frontend
cd frontend
npm install
npm start
```

## License

MIT - see LICENSE.
