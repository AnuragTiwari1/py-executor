from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
from code_executor import PythonCodeTool
from fastapi_mcp import FastApiMCP

class CodeExecutionRequest(BaseModel):
    code: str
    stdin: Optional[str] = ""

app = FastAPI()
code_executor = PythonCodeTool()

# Create and mount MCP
@app.post('/execute-python', operation_id="execute_python", summary="Execute Python code to return the results")
async def execute_python_direct(request: CodeExecutionRequest) -> Dict[str, Any]:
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
            "result": output,
            "has_error": has_error,
            "executed_code": executed_code
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

mcp = FastApiMCP(app,
        name="My FastAPI MCP",
        description="an mcp tool to execute python code to get result",
    )

mcp.mount_http()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
