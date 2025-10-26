from fastapi import FastAPI, HTTPException
# from fastapi_mcp import MCPRouter, DataRequest
from typing import Dict, Any, Optional
from code_executor import PythonCodeTool

app = FastAPI()
# mcp = MCPRouter()
# app.include_router(mcp.router)

code_executor = PythonCodeTool()

# @mcp.data_processor("python/execute")
@app.post('/execute-python')
async def execute_python(request: DataRequest) -> Dict[str, Any]:
    """
    Execute Python code using the MCP protocol.
    Request format:
    {
        "code": "print('Hello World')",
        "stdin": "optional input"
    }
    """
    try:
        data = request.data
        code = data.get("code")
        stdin = data.get("stdin", "")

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
