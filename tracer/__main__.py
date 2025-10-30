"""
Entry point for running tracer as a module.
Usage: python -m tracer
"""

from tracer.reader import read_traces, print_trace_tree

if __name__ == "__main__":
    print("Reading traces from trace_log.jsonl...")
    try:
        spans = read_traces()
        print_trace_tree(spans)
    except FileNotFoundError:
        print("❌ Error: trace_log.jsonl not found.")
        print("Run 'python -m examples.demo' first to generate traces.")

