# Tracer

A Python tracing library using monkey patching for concurrent threads. Automatically trace function calls and HTTP requests without modifying your business logic.

## Features

- 🔍 **Automatic tracing** - Monkey-patch functions and libraries for automatic instrumentation
- 🧵 **Thread-safe** - Uses `contextvars` to handle concurrent threads correctly
- 📊 **Hierarchical spans** - Track parent-child relationships between operations
- 🔌 **Extensible** - Easy to add instrumentation for any library or custom function
- 📝 **JSONL output** - Traces saved in JSON Lines format for easy processing

## Project Structure

```
tracer/
├── __init__.py                        # Main API exports
├── core.py                            # Tracer and Span classes
├── instrumentation/                   # Instrumentation modules
│   ├── __init__.py
│   ├── instrumentation_requests.py   # Instruments requests library
│   └── app_functions.py              # Instruments custom app functions
└── reader.py                          # Utilities for reading traces

examples/
├── app.py                             # Plain business logic (no tracing code)
├── demo.py                            # Demo with instrumentation
└── main.py                            # Simple example

trace_log.jsonl                        # Output file with trace data
```

## Installation

### Prerequisites

- Python 3.7+
- `requests` library

### Install Dependencies

```bash
pip install requests
```

## How to Run

### Method 1: Run as a Module (Recommended)

Run directly as Python modules from the project root:

```bash
# Run the demo
python -m examples.demo

# View the trace tree (shorthand)
python -m tracer.reader

```


### Expected Output

**Running the demo:**
```
Tracing GET request
Tracing GET request
('https://httpbin.org/get',) {}
('https://example.com',) {}
✅ Done! Check trace_log.jsonl
```

**Viewing the trace tree:**
```
Reading traces from trace_log.jsonl...
↳ fetch(https://example.com) - 0.896s.      1761802351.972
  ↳ GET request - 0.790s.      1761802351.972
    ↳ Session.send - 0.786s.      1761802351.976
↳ fetch(https://httpbin.org/get) - 1.156s.      1761802351.972
  ↳ GET request - 1.054s.      1761802351.972
    ↳ Session.send - 1.050s.      1761802351.976
↳ run_concurrent - 1.157s.      1761802351.972
```
