"""
Utilities for reading and displaying trace logs.
"""

import json
import os

def print_trace_tree(spans):
    """Print a tree with timing information."""
    # Group spans by parent
    children = {}
    for span in spans:
        parent = span["parent_id"]
        if parent not in children:
            children[parent] = []
        children[parent].append(span)
    
    def print_span(span_id, indent=0):
        for span in children.get(span_id, []):
            duration = span["end_time"] - span["start_time"]
            prefix = "  " * indent + "↳ "
            print(f"{prefix}{span['name']} - {duration:.3f}s.      {span["start_time"]:.3f}")
            print_span(span["span_id"], indent + 1)
    
    # Start with root spans (parent_id = None)
    print_span(None)

def read_traces(file_path=None):
    """
    Read trace spans from a JSONL file.

    Args:
        file_path: Path to the trace log file (default: trace_log.jsonl in current directory)

    Returns:
        List of span dictionaries
    """
    if file_path is None:
        # Default to trace_log.jsonl in the current working directory
        file_path = "trace_log.jsonl"

    spans = []
    with open(file_path, "r") as f:
        for line in f:
            spans.append(json.loads(line))
    return spans


if __name__ == "__main__":
    spans = read_traces()
    print_trace_tree(spans)

