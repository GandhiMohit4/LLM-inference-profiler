
from pathlib import Path

import yaml

from pydantic import BaseModel, Field


class BenchmarkConfig(BaseModel):
    name: str
    endpoint: str
    model: str
    api_key: str = "EMPTY"
    concurrency: list[int]
    requests_per_concurrency: int
    timeout_seconds: int = 120
    warmup_requests: int = 3
    max_tokens: int = 128
    temperature: float = 0.0

    @classmethod
    def validate_config(cls, data):
        config = cls(**data)

        if not config.concurrency:
            raise ValueError("Concurrency list cannot be empty")

        if any(c <= 0 for c in config.concurrency):
            raise ValueError("Concurrency values must be positive")

        if config.requests_per_concurrency <= 0:
            raise ValueError("Requests must be positive")

        return config


class PrometheusConfig(BaseModel):

    url: str
    enabled: bool = True
    scrape_interval_seconds: int = 2


class GPUConfig(BaseModel):
    enabled: bool = True
    metrics: list[str] = Field(default_factory=list)


class CostConfig(BaseModel):
    gpu_hourly_rate: float
    currency: str = "USD"


class OutputConfig(BaseModel):

    directory: str = "reports"


class AppConfig(BaseModel):
    benchmark: BenchmarkConfig
    prometheus: PrometheusConfig
    gpu: GPUConfig
    cost: CostConfig
    output: OutputConfig


def load_config(path: str) -> AppConfig:

    config_path = Path(path)
    if not config_path.exists():
        raise FileNotFoundError(
            f"Configuration not found: {path}"
        )
    with config_path.open() as file:
        data = yaml.safe_load(file)

    return AppConfig(
        benchmark=BenchmarkConfig.validate_config(
            data["benchmark"]
        ),
        prometheus=data["prometheus"],
        gpu=data["gpu"],
        cost=data["cost"],
        output=data["output"],
    )