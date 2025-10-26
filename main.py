from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
from code_executor import PythonCodeTool
from fastapi_mcp import MCPRouter, MCPManifest

class CodeExecutionRequest(BaseModel):
    code: str
    stdin: Optional[str] = ""

app = FastAPI()
code_executor = PythonCodeTool()

# Create MCP router with manifest
mcp = MCPRouter(
    manifest=MCPManifest(
        name_for_human="Python Code Executor",
        name_for_model="python_code_executor",
        description_for_human="Execute Python code snippets securely",
        description_for_model="Service that executes Python code snippets in a controlled environment"
    )
)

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
            "result": output,
            "has_error": has_error,
            "executed_code": executed_code
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Add MCP capability
@mcp.action(
    name="execute_python",
    description="Execute Python code with optional stdin input",
    input_schema={
        "type": "object",
        "properties": {
            "code": {
                "type": "string",
                "description": "Python code to execute"
            },
            "stdin": {
                "type": "string",
                "description": "Optional input to provide to the program"
            }
        },
        "required": ["code"]
    }
)
async def mcp_execute_python(code: str, stdin: str = "") -> Dict[str, Any]:
    """Execute Python code through MCP."""
    result = await execute_python(CodeExecutionRequest(code=code, stdin=stdin))
    return result

# Include MCP router in the app
app.include_router(mcp)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
