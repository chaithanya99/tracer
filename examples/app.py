"""
Simple application with functions that can be instrumented.
This file has NO tracing code - it's just plain business logic.
"""
import time
import threading
import requests


def fetch(url):
    """Fetch a URL using requests."""
    requests.get(url)
    time.sleep(0.1)


def run_concurrent():
    """Run multiple fetch operations concurrently."""
    urls = ["https://example.com", "https://httpbin.org/get"]
    threads = [threading.Thread(target=fetch, args=(u,)) for u in urls]
    [t.start() for t in threads]
    [t.join() for t in threads]

