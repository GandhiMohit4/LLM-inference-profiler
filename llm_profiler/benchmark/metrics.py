
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class RequestMetrics:
    request_id: int
    success: bool = False
    ttft_ms: Optional[float] = None
    itl_ms: Optional[float] = None
    latency_ms: Optional[float] = None
    output_tokens: int = 0
    generation_tokens_per_second: float = 0.0
    error: Optional[str] = None
    chunk_timestamps: list[float] = field(
        default_factory=list
    )


@dataclass
class BenchmarkMetrics:

    concurrency: int
    total_requests: int
    successful_requests: int
    failed_requests: int
    duration_seconds: float
    requests_per_second: float
    aggregate_tokens_per_second: float
    ttft_p50_ms: float
    ttft_p95_ms: float
    ttft_p99_ms: float
    itl_p50_ms: float
    itl_p95_ms: float
    latency_p50_ms: float
    latency_p95_ms: float
    latency_p99_ms: float
    error_rate_percent: float
