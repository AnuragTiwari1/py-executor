from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
from code_executor import PythonCodeTool

class CodeExecutionRequest(BaseModel):
    code: str
    stdin: Optional[str] = ""

app = FastAPI()
code_executor = PythonCodeTool()

@app.post('/execute-python')
async def execute_python(request: CodeExecutionRequest) -> Dict[str, Any]:
    """
    Execute Python code.
    Request format:
    {
        "code": "print('Hello World')",
        "stdin": "optional input"
    }
    """
    try:
        code = request.code
        stdin = request.stdin

        if not code:
            raise HTTPException(status_code=400, detail="No code provided")

        # Format code in a way that our executor expects
        formatted_code = f"```python\n{code}\n```"

        # Execute the code using our PythonCodeTool
        output, has_error, executed_code = code_executor.conduct_action(formatted_code, {"stdin": stdin})

        return {
            "output": output,
            "has_error": has_error,
            "executed_code": executed_code
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
