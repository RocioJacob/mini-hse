from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter(
    "app_request_count", "Total de requests", ["method", "endpoint", "http_status"]
)
REQUEST_LATENCY = Histogram(
    "app_request_latency_seconds", "Latencia por request", ["endpoint"]
)
