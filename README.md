<div align="center">

# apieasy

**A minimal and elegant Python micro-framework for building REST APIs**

[![PyPI version](https://img.shields.io/pypi/v/apieasy.svg)](https://pypi.org/project/apieasy/)
[![Python versions](https://img.shields.io/pypi/pyversions/apieasy.svg)](https://pypi.org/project/apieasy/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/sai-AIstacker/apieasy.svg?style=social)](https://github.com/sai-AIstacker/apieasy)
[![Downloads](https://img.shields.io/pypi/dm/apieasy.svg)](https://pypi.org/project/apieasy/)

*No Flask. No FastAPI. No heavy frameworks. Just clean Python functions that automatically become API endpoints.*

[Installation](#installation) •
[Quick Start](#quick-start) •
[Documentation](#api-reference) •
[Contributing](#contributing)

</div>

---

```python
from apieasy import get, post, run

@get("/hello")
def hello():
    return {"message": "Hello World"}

run()
```

<div align="center">
  <img src="https://raw.githubusercontent.com/sai-AIstacker/apieasy/main/assets/demo.gif" alt="apieasy demo" width="600">
</div>

## Installation

Install from PyPI:

```bash
pip install apieasy
```

Install latest version from GitHub:

```bash
pip install git+https://github.com/sai-AIstacker/apieasy.git
```

## Quick Start

Create a file named `app.py`:

```python
from apieasy import get, post, run

@get("/hello")
def hello():
    return {"msg": "Hello from apieasy"}

@post("/add")
def add(data):
    return {"result": data["a"] + data["b"]}

run()
```

Run the server:

```bash
python app.py
```

Open your browser to:

```
http://127.0.0.1:8000/hello
```

## Features

* **Simple decorators**: `@get`, `@post`
* **Automatic JSON conversion**
* **Automatic error handling**
* **Lightweight routing engine**
* **Zero external dependencies**
* **Built on Python's standard library**
* **CLI support**: `apieasy run`

## CLI Usage

Start server via CLI:

```bash
apieasy --host 127.0.0.1 --port 8000
```

### Options

| Flag | Description |
|------|-------------|
| `--host` | Server host (default: `127.0.0.1`) |
| `--port` | Port number (default: `8000`) |

## API Reference

### `@get(path)`

Registers a GET endpoint.

```python
@get("/users")
def users():
    return {"users": ["Sai", "Alex", "John"]}
```

### `@post(path)`

Registers a POST endpoint. The function receives parsed JSON from the request body.

```python
@post("/sum")
def sum_handler(data):
    return {"total": data["a"] + data["b"]}
```

### `run(host="127.0.0.1", port=8000)`

Starts the API server.

## Why Use apieasy?

* Extremely simple to learn
* Clean decorator syntax
* Fast for prototyping
* Perfect for learning API fundamentals
* Great for small services and scripts

## Contributing

Contributions are welcome! Open an issue or pull request at:

**[https://github.com/sai-AIstacker/apieasy](https://github.com/sai-AIstacker/apieasy)**

### Development Setup

```bash
# Clone the repository
git clone https://github.com/sai-AIstacker/apieasy.git
cd apieasy

# Install in development mode
pip install -e .
```

## License

Released under the MIT License.

---

<div align="center">

**[Star us on GitHub](https://github.com/sai-AIstacker/apieasy)** if you find this project useful!

 by [sai-AIstacker](https://github.com/sai-AIstacker) 

</div>