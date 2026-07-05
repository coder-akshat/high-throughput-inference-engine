# High-Throughput Concurrent LLM Batching & Inference Engine

A lightweight, high-performance systems engineering prototype built in Python to tackle streaming backpressure and resource constraints when executing local LLM inference. 

The architecture implements a **Dynamic Batching Scheduler** that groups independent concurrent payloads into single vectorized matrices to optimize hardware compute cycles.

## 🚀 Key Architectural Features
- **Multi-Threaded Ingestion Layer**: Simulates real-time data influx without freezing the core application pipeline using thread-safe, in-memory queues.
- **Dynamic Batching Scheduler**: Monitors payload density and automatically balances queue latency vs. system throughput based on batch size limits and timeout thresholds.
- **On-Device Edge Inference**: Integrates a 4-bit quantized `SmolLM2-135M` model using `llama.cpp` to execute localized inference directly on standard CPU architectures.
- **Live Metrics Evaluation**: Computes real-time benchmarking metrics, tracking system processing throughput (`requests/sec`) and execution latency profiles.

## 🛠️ Performance Metrics (Local CPU Benchmarks)
- **Batch Size 3 Latency**: ~0.36 seconds
- **Peak System Throughput**: **8.27 requests/second**

## 💻 Setup and Installation

1. Clone the repository:
```bash
git clone https://github.com
cd high-throughput-inference-engine
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the engine:
```bash
python pipeline.py
```
