"""
Demo application showing concurrent request tracing.

This demonstrates how instrumentation works:
1. examples/app.py contains plain business logic (no tracing)
2. tracer/instrumentation modules monkey-patch the functions
3. This file just imports the instrumentation and runs the app
"""

# Import instrumentation modules - this applies the monkey patches
from tracer.instrumentation import instrumentation_requests
from tracer.instrumentation import app_functions

# Import the app functions (now instrumented!)
from examples.app import run_concurrent

if __name__ == "__main__":
    run_concurrent()
    print("✅ Done! Check trace_log.jsonl")
