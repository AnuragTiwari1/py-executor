from fastapi import FastAPI, HTTPException, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import Dict, Any, Optional, List, Literal
from code_executor import PythonCodeTool
import json

class CodeExecutionRequest(BaseModel):
    code: str
    stdin: Optional[str] = ""

class MCPActionRequest(BaseModel):
    action: str
    action_input: Dict[str, Any] = Field(default_factory=dict)

class MCPCapability(BaseModel):
    name: str
    description: str
    input_schema: Dict[str, Any]
    output_schema: Dict[str, Any]

class MCPManifest(BaseModel):
    schema_version: str = "v1"
    name_for_human: str = "Python Code Executor"
    name_for_model: str = "python_code_executor"
    description_for_human: str = "Execute Python code snippets securely"
    description_for_model: str = "Service that executes Python code snippets in a controlled environment"
    auth: Dict[str, Any] = Field(default_factory=dict)
    api: Dict[str, Any] = {
        "type": "openapi",
        "url": "/openapi.json"
    }
    capabilities: List[MCPCapability] = [
        MCPCapability(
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
            },
            output_schema={
                "type": "object",
                "properties": {
                    "output": {
                        "type": "string",
                        "description": "Program output or error message"
                    },
                    "has_error": {
                        "type": "boolean",
                        "description": "Whether the execution resulted in an error"
                    },
                    "executed_code": {
                        "type": "string",
                        "description": "The code that was executed"
                    }
                }
            }
        )
    ]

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
            "result": output,
            "has_error": has_error,
            "executed_code": executed_code
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# MCP endpoints
@app.get("/.well-known/mcp-manifest")
async def get_manifest() -> MCPManifest:
    """Return the MCP manifest describing this service's capabilities."""
    return MCPManifest()

@app.get("/mcp")
async def get_mcp_info() -> JSONResponse:
    """Get MCP service information."""
    return JSONResponse(content={
        "status": "success",
        "schema_version": "v1",
        "service_available": True,
        "message": "Python Code Executor MCP service is running"
    })

@app.post("/mcp")
async def post_mcp_info() -> JSONResponse:
    """Health check and service status."""
    return JSONResponse(content={
        "status": "success",
        "schema_version": "v1",
        "service_available": True,
        "message": "Python Code Executor MCP service is ready to accept requests"
    })

@app.post("/mcp/actions/{action_name}")
async def handle_action(action_name: str, request: MCPActionRequest) -> JSONResponse:
    """Handle MCP action requests."""
    if action_name != "execute_python":
        raise HTTPException(status_code=404, detail=f"Action {action_name} not found")

    try:
        # Convert the action input to our CodeExecutionRequest format
        code_request = CodeExecutionRequest(
            code=request.action_input.get("code", ""),
            stdin=request.action_input.get("stdin", "")
        )

        # Execute the code
        result = await execute_python(code_request)

        # Return the result in MCP format
        return JSONResponse(content={
            "status": "success",
            "output": result
        })
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={
                "status": "error",
                "error": {
                    "code": "execution_error",
                    "message": str(e)
                }
            }
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
