"""
Instrumentation for custom application functions.
Demonstrates how to monkey-patch user-defined functions for tracing.
"""

from tracer.core import Tracer
import examples.app

# Global tracer instance for app instrumentation
tracer = Tracer()

# Store original functions
original_fetch = examples.app.fetch
original_run_concurrent = examples.app.run_concurrent


def traced_fetch(url):
    """Traced version of fetch function."""
    span = tracer.start_span(f"fetch({url})")
    try:
        return original_fetch(url)
    finally:
        tracer.end_span()


def traced_run_concurrent():
    """Traced version of run_concurrent function."""
    span = tracer.start_span("run_concurrent")
    try:
        return original_run_concurrent()
    finally:
        tracer.end_span()


# Apply monkey patches
examples.app.fetch = traced_fetch
examples.app.run_concurrent = traced_run_concurrent


__all__ = ['tracer']

