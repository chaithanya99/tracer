import json
import uuid
import contextvars
import time

current_span_var = contextvars.ContextVar("current_span", default=None)
class Tracer:
    def __init__(self,logfile="trace_log.jsonl"):
        self.list_of_spans = []
        self.file_path = logfile
        self.file_handle = open(self.file_path, "a")
    def start_span(self,name):
        span= Span(name,current_span_var.get())
        self.list_of_spans.append(span)
        current_span_var.set(span)
        return span
    def end_span(self):
        span = current_span_var.get()
        if span:
            span.end()
            self.file_handle.write(json.dumps(span.to_dict()) + "\n")
            self.file_handle.flush()
            current_span_var.set(span.parent)

class Span:
    def __init__(self, name,parent=None):
        self.name = name
        self.start_time = time.time()
        self.end_time = None
        self.parent = parent
        self.children = []
        self.span_id = uuid.uuid4().hex
        if parent:
            parent.children.append(self)
    def end(self):
        self.end_time = time.time()
    def to_dict(self):
        return {
            "name": self.name,
            "start_time": self.start_time,
            "end_time": self.end_time,
            "span_id": self.span_id,
            "parent_id": self.parent.span_id if self.parent else None,
            "children": [c.span_id for c in self.children]
        }
