"""
Tracer - A Python tracing library using monkey patching for concurrent threads.

Main exports:
- Tracer: Main tracer class for creating and managing spans
- Span: Individual trace span
- instrumentation: Subpackage containing instrumentation modules
- reader: Utilities for reading and displaying traces
"""

from tracer.core import Tracer, Span
from tracer import instrumentation
from tracer import reader

__all__ = ['Tracer', 'Span', 'instrumentation', 'reader']
__version__ = '0.1.0'
