"""Generate reproducible synthetic warehouse telemetry for the capstone."""
from pathlib import Path
import numpy as np
import pandas as pd


def generate_data(n_rows=8000, random_state=42):
    rng = np.random.default_rng(random_state)
    services = np.array(["WMS", "Integration", "Message Queue", "RF Service", "Batch"])
    service = rng.choice(services, n_rows, p=[.30, .25, .18, .17, .10])

    # Persistent stress creates short-term temporal signal.
    stress = np.zeros(n_rows, dtype=int)
    for i in range(1, n_rows):
        stress[i] = int(rng.random() < (.72 if stress[i-1] else .035))

    cpu = np.clip(rng.normal(53, 13, n_rows) + stress*rng.normal(27, 7, n_rows), 3, 100)
    memory = np.clip(rng.normal(58, 12, n_rows) + stress*rng.normal(18, 6, n_rows), 5, 100)
    latency = rng.lognormal(np.log(145), .38, n_rows) * np.where(stress, rng.uniform(2, 3.8, n_rows), 1)
    error = np.clip(rng.beta(1.1, 55, n_rows) + stress*rng.uniform(.035, .13, n_rows), 0, 1)
    queue = rng.poisson(14, n_rows) + stress*rng.poisson(38, n_rows)
    sync = rng.gamma(2, 9, n_rows) + stress*rng.gamma(3, 18, n_rows)

    # The label is an event in one of the next three 5-minute intervals.
    event = ((latency > 430) | (error > .075) | (cpu > 88) |
             (queue > 58) | (sync > 85)).astype(int)
    future = np.zeros(n_rows, dtype=int)
    for step in range(1, 4):
        future[:-step] = np.maximum(future[:-step], event[step:])

    frame = pd.DataFrame({
        "timestamp": pd.date_range("2025-01-01", periods=n_rows, freq="5min"),
        "service": service,
        "cpu_utilization_pct": cpu.round(2),
        "memory_utilization_pct": memory.round(2),
        "response_latency_ms": latency.round(2),
        "error_rate": error.round(4),
        "queue_depth": queue.astype(int),
        "inventory_sync_delay_sec": sync.round(2),
        "incident_within_15min": future,
    })
    return frame.iloc[:-3].reset_index(drop=True)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    target = root / "data/raw/warehouse_telemetry_synthetic.csv"
    target.parent.mkdir(parents=True, exist_ok=True)
    df = generate_data()
    df.to_csv(target, index=False)
    print(f"Created {target} with {len(df):,} rows")
    print(df.incident_within_15min.value_counts(normalize=True))
