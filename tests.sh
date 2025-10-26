#!/bin/bash

# Test 1: Basic Hello World
echo "Test 1: Basic Hello World"
curl -X POST http://192.168.1.113:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "print(\"Hello World\")", "stdin": "optional input"}'

echo -e "\n\n"

# Test 2: Mathematical calculation
echo "Test 2: Mathematical calculation"
curl -X POST http://192.168.1.113:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "a = 10\nb = 20\nprint(f\"Sum: {a + b}\")", "stdin": ""}'

echo -e "\n\n"

# Test 3: Input handling
echo "Test 3: Input handling"
curl -X POST http://192.168.1.113:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "name = input(\"Enter your name: \")\nprint(f\"Hello, {name}!\")", "stdin": "John"}'

echo -e "\n\n"

# Test 4: Error handling
echo "Test 4: Error handling"
curl -X POST http://192.168.1.113:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "print(undefined_variable)", "stdin": ""}'

echo -e "\n\n"

# Test 5: Loop example
echo "Test 5: Loop example"
curl -X POST http://192.168.1.113:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "for i in range(5):\n    print(f\"Count: {i}\")", "stdin": ""}'

echo -e "\n\n"

# Test 6: Timeout test with infinite loop
echo "Test 6: Timeout test"
curl -X POST http://192.168.1.113:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "import time\nwhile True:\n    print(\"Running...\")\n    time.sleep(1)", "stdin": ""}'

echo -e "\n\n"

# Test 7: MCP Base Endpoints
echo "Test 7.1: Get MCP Info"
curl -X GET http://192.168.1.113:8000/mcp

echo -e "\n\n"

echo "Test 7.2: Post MCP Info"
curl -X POST http://192.168.1.113:8000/mcp

echo -e "\n\n"

echo "Test 7.3: Get MCP Manifest"
curl -X GET http://192.168.1.113:8000/.well-known/mcp-manifest

echo -e "\n\n"

# Test 8: MCP Action
echo "Test 8: Execute Python via MCP"
curl -X POST http://192.168.1.113:8000/mcp/actions/execute_python \
-H "Content-Type: application/json" \
-d '{
    "action": "execute_python",
    "action_input": {
        "code": "print(\"Hello from MCP!\")",
        "stdin": ""
    }
}'