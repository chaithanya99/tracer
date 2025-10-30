"""
Instrumentation for the requests library.
Automatically traces HTTP requests made with the requests library.
"""

import requests
from tracer.core import Tracer

# Global tracer instance for requests instrumentation
tracer = Tracer()

# Store original methods
original_get = requests.get
original_send = requests.Session.send


def traced_get(*args, **kwargs):
    """Traced version of requests.get"""
    span = tracer.start_span("GET request")
    print("Tracing GET request")
    print(args, kwargs)
    try:
        return original_get(*args, **kwargs)
    finally:
        tracer.end_span()


def traced_send(self, *args, **kwargs):
    """Traced version of requests.Session.send"""
    span = tracer.start_span("Session.send")
    try:
        return original_send(self, *args, **kwargs)
    finally:
        tracer.end_span()


# Apply monkey patches
requests.get = traced_get
requests.Session.send = traced_send


__all__ = ['tracer']

