from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from .koala_runner import run_koala_code

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/run")
async def run_code(request: Request):
    data = await request.json()
    code = data.get("code", "")
    mode = data.get("mode", "interpret")  # "interpret" (default) or "compile"
    output = run_koala_code(code, mode=mode)
    return {"output": output}

