# Python Code Executor Service

A FastAPI-based service that executes Python code snippets securely via HTTP requests.

## Requirements

- Python 3.x
- uv (Python package installer)
- Linux system with systemd (for running as a service)

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd executor-mcp
```

### 2. Set up the service on Linux

#### A. Manual Setup and Testing

1. Create and activate virtual environment using uv:

```bash
uv venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
uv pip install -r requirements.txt
```

3. Run the server manually (for testing):

```bash
python main.py
```

The server will start on `http://0.0.0.0:8000`

#### B. Setup as a System Service

1. Create the service directory and copy files:

```bash
sudo mkdir -p /opt/executor-mcp
sudo cp -r * /opt/executor-mcp/
cd /opt/executor-mcp
```

2. Create virtual environment and install dependencies:

```bash
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

3. Set proper permissions:

```bash
sudo chown -R www-data:www-data /opt/executor-mcp
sudo chmod -R 755 /opt/executor-mcp
```

4. Install the systemd service:

```bash
sudo cp python-executor.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable python-executor
sudo systemctl start python-executor
```

### Service Management Commands

Check service status:

```bash
sudo systemctl status python-executor
```

View logs:

```bash
sudo journalctl -u python-executor -f
```

Start/Stop/Restart service:

```bash
sudo systemctl start python-executor
sudo systemctl stop python-executor
sudo systemctl restart python-executor
```

## API Usage

The service exposes a single endpoint that executes Python code:

- **URL**: `/execute-python`
- **Method**: `POST`
- **Content-Type**: `application/json`

### Request Format

```json
{
    "code": "print('Hello World')",
    "stdin": "optional input"
}
```

### Example Tests

1. Basic Hello World:

```bash
curl -X POST http://localhost:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "print(\"Hello World\")", "stdin": ""}'
```

2. Mathematical calculation:

```bash
curl -X POST http://localhost:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "a = 10\nb = 20\nprint(f\"Sum: {a + b}\")", "stdin": ""}'
```

3. Input handling:

```bash
curl -X POST http://localhost:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "name = input(\"Enter your name: \")\nprint(f\"Hello, {name}!\")", "stdin": "John"}'
```

4. Error handling test:

```bash
curl -X POST http://localhost:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "print(undefined_variable)", "stdin": ""}'
```

5. Loop example:

```bash
curl -X POST http://localhost:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "for i in range(5):\n    print(f\"Count: {i}\")", "stdin": ""}'
```

6. Timeout test:

```bash
curl -X POST http://localhost:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "import time\nwhile True:\n    print(\"Running...\")\n    time.sleep(1)", "stdin": ""}'
```

## Security Considerations

- The service runs code in a controlled environment
- Make sure to properly secure the endpoint if exposed to the internet
- Consider adding authentication if needed
- The service runs as www-data user for security

## Troubleshooting

1. If the service fails to start, check the logs:

```bash
sudo journalctl -u python-executor -f
```

2. Check if the virtual environment is properly set up:

```bash
ls -l /opt/executor-mcp/.venv/bin/python
```

3. Verify permissions:

```bash
ls -l /opt/executor-mcp
ls -l /opt/executor-mcp/.venv
```

The server will start on `http://0.0.0.0:8000`

#### B. Setup as a System Service

1. Create the service directory and copy files:
```bash
sudo mkdir -p /opt/executor-mcp
sudo cp -r * /opt/executor-mcp/
cd /opt/executor-mcp
```

2. Create virtual environment and install dependencies:
```bash
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

3. Set proper permissions:
```bash
sudo chown -R www-data:www-data /opt/executor-mcp
sudo chmod -R 755 /opt/executor-mcp
```

4. Install the systemd service:
```bash
sudo cp python-executor.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable python-executor
sudo systemctl start python-executor
```

### Service Management Commands

Check service status:
```bash
sudo systemctl status python-executor
```

View logs:
```bash
sudo journalctl -u python-executor -f
```

Start/Stop/Restart service:
```bash
sudo systemctl start python-executor
sudo systemctl stop python-executor
sudo systemctl restart python-executor
```

## API Usage

The service exposes a single endpoint that executes Python code:

- **URL**: `/execute-python`
- **Method**: `POST`
- **Content-Type**: `application/json`

### Request Format

```json
{
    "code": "print('Hello World')",
    "stdin": "optional input"
}
```

### Example Tests

Here are some example curl commands to test the service:

1. Basic Hello World:
```bash
curl -X POST http://localhost:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "print(\"Hello World\")", "stdin": ""}'
```

2. Mathematical calculation:
```bash
curl -X POST http://localhost:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "a = 10\nb = 20\nprint(f\"Sum: {a + b}\")", "stdin": ""}'
```

3. Input handling:
```bash
curl -X POST http://localhost:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "name = input(\"Enter your name: \")\nprint(f\"Hello, {name}!\")", "stdin": "John"}'
```

4. Error handling test:
```bash
curl -X POST http://localhost:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "print(undefined_variable)", "stdin": ""}'
```

5. Loop example:
```bash
curl -X POST http://localhost:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "for i in range(5):\n    print(f\"Count: {i}\")", "stdin": ""}'
```

6. Timeout test:
```bash
curl -X POST http://localhost:8000/execute-python \
-H "Content-Type: application/json" \
-d '{"code": "import time\nwhile True:\n    print(\"Running...\")\n    time.sleep(1)", "stdin": ""}'
```

## Security Considerations

- The service runs code in a controlled environment
- Make sure to properly secure the endpoint if exposed to the internet
- Consider adding authentication if needed
- The service runs as www-data user for security

## Troubleshooting

1. If the service fails to start, check the logs:
```bash
sudo journalctl -u python-executor -f
```

2. Check if the virtual environment is properly set up:
```bash
ls -l /opt/executor-mcp/.venv/bin/python
```

3. Verify permissions:
```bash
ls -l /opt/executor-mcp
ls -l /opt/executor-mcp/.venv
```
