# Zero-Cost Local Hardware & Runtime Specification (8GB RAM / No GPU)

**Document ID:** `research/02-hardware-and-local-runtime-spec`  
**Target Hardware:** Windows 10/11 64-bit, 8GB Shared RAM, 512GB NVMe SSD, Integrated Graphics (Intel UHD/Iris Xe / AMD Radeon Vega)  
**Domain:** Defensive AI Engineering & AI Application Security (AI AppSec)  
**Cost Target:** \$0.00 (Zero financial cost, 100% free open-source tools & cloud free-tiers)

---

## 1. System Memory Budget & Constraints Analysis

Operating on an 8GB RAM host without a discrete GPU means that the physical system memory is shared dynamically between the Windows operating system, graphical display framebuffers, background system processes, developer tooling, and AI runtimes.

Exceeding physical RAM forces the Windows Virtual Memory Manager into aggressive page file swapping (`pagefile.sys`). On an SSD, this results in severe I/O thrashing, dramatic UI stuttering, thread lockups, and unrecoverable `Out Of Memory` (OOM) process crashes.

### 1.1 Strict 8GB Physical Memory Allocation Budget

| Component | Resident Memory Footprint (RAM) | Notes & Tuning |
| :--- | :--- | :--- |
| **Windows 10/11 OS & Core Services** | 2.8 GB – 3.2 GB | Baseline with unnecessary background apps disabled |
| **Integrated GPU VRAM Reservation** | 256 MB – 512 MB | Dynamic aperture / shared framebuffer |
| **IDE / Code Editor (VS Code / Cursor)** | 450 MB – 650 MB | Tuned profile (no heavy language servers / indexing bloat) |
| **Browser (Docs / AI Studio / GitHub)** | 500 MB – 750 MB | Max 2–3 active tabs, memory saver enabled |
| **Application Runtime (FastAPI + SQLite)** | 120 MB – 250 MB | Single Uvicorn worker process + SQLite in-process memory |
| **Local In-Process Embedding Engine** | 150 MB – 250 MB | FastEmbed ONNX quantized runtime (`bge-small-en-v1.5`) |
| **Maximum Safe Headroom for Local LLM** | **2.5 GB – 3.2 GB** | **Absolute ceiling for local model weights + KV cache** |
| **Emergency OS Safety Margin** | ~500 MB | Buffer to prevent pagefile thrashing |
| **Total System Memory** | **8.0 GB** | **100% Allocated** |

> [!CAUTION]
> **The 3.5GB Hard Ceiling Rule**: Any local model runtime whose resident footprint (weights + context KV cache + runtime overhead) exceeds 3.5GB will destabilize the Windows operating system, trigger heavy page swapping, and lock the system. Models in the 7B–8B parameter class (e.g., Llama-3.1-8B, Qwen-2.5-7B) require 5.5GB–6.5GB of RAM in Q4 quantization and are strictly out of bounds for local execution on this host.

---

## 2. Local Small Language Models (SLMs) on Windows

For local offline development, unit tests, defensive guardrail filters, and local prompt injection scanners, Small Language Models (SLMs) quantized to 4-bit (`Q4_K_M`) via Ollama or `llama.cpp` provide responsive CPU inference within the 2.5GB–3.2GB budget.

### 2.1 Model Evaluation Matrix (Quantized GGUF / Q4_K_M)

| Model Tag | Parameters | GGUF File Size | Runtime RAM (2048 Ctx) | CPU Speed (x86-64) | Viability on 8GB Host |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`qwen2.5:1.5b`** | 1.54B | 1.0 GB | **1.8 GB – 2.0 GB** | 25 – 35 t/s | **Primary Recommended Daily Driver** |
| **`llama3.2:1b`** | 1.23B | 1.3 GB | **2.0 GB – 2.3 GB** | 30 – 45 t/s | **Ultra-Fast Classifier / Guardrail** |
| **`llama3.2:3b`** | 3.21B | 2.0 GB | **3.2 GB – 3.6 GB** | 12 – 18 t/s | **Upper Safe Limit** (Close browser/IDE tabs) |
| **`smollm2:1.7b`** | 1.71B | 1.0 GB | **1.6 GB – 1.9 GB** | 28 – 38 t/s | **Lightweight Alternative** |
| **`phi3.5:mini`** | 3.82B | 2.2 GB | **3.5 GB – 3.9 GB** | 8 – 14 t/s | **Marginal / High Risk of Thrashing** |
| **`llama3.1:8b`** | 8.03B | 4.7 GB | **5.8 GB – 6.5 GB** | 2 – 5 t/s | **PROHIBITED (Will crash/thrash 8GB host)** |
| **`qwen2.5:7b`** | 7.61B | 4.7 GB | **5.6 GB – 6.2 GB** | 2 – 4 t/s | **PROHIBITED (Will crash/thrash 8GB host)** |

### 2.2 Memory Mechanics: Model Weights vs. KV Cache Scaling

Model memory consumption is not static; it is defined by:
$$\text{Total Memory} = \text{Model Weights} + \text{KV Cache Memory} + \text{Runtime Scratch Buffers}$$

Where Key-Value (KV) cache memory scales linearly with context length:
$$\text{KV Cache (Bytes)} = 2 \times n_{\text{layers}} \times n_{\text{kv\_heads}} \times d_{\text{head}} \times \text{Context Length} \times \text{Bytes Per Element}$$

- At default 32,768 (32k) or 131,072 (128k) token context windows, the KV cache alone allocates **1.0 GB to 3.5 GB of additional memory**, immediately pushing a 3B model into an OOM crash.
- Limiting the context window to **2,048 tokens** reduces KV cache memory to **100 MB – 250 MB**, keeping the model safely inside physical RAM.

### 2.3 Ollama Configuration for Zero OOM on Windows

Ollama runs as a background service on Windows (`ollama.exe`). By default, Ollama can keep up to 3 models in memory and process parallel requests, which causes instant memory exhaustion on 8GB machines.

#### Step 1: Set Permanent Windows Environment Variables
Open PowerShell and configure the Ollama server environment:

```powershell
# Limit concurrent request context allocations to 1
[System.Environment]::SetEnvironmentVariable("OLLAMA_NUM_PARALLEL", "1", "User")

# Restrict simultaneously loaded models to 1 (evicts old model when switching)
[System.Environment]::SetEnvironmentVariable("OLLAMA_MAX_LOADED_MODELS", "1", "User")

# Unload models after 5 minutes of inactivity to restore RAM to IDE/OS
[System.Environment]::SetEnvironmentVariable("OLLAMA_KEEP_ALIVE", "5m", "User")

# Security: Bind strictly to localhost loopback (prevent network exposure)
[System.Environment]::SetEnvironmentVariable("OLLAMA_HOST", "127.0.0.1:11434", "User")
```

> [!IMPORTANT]
> After setting these variables, quit Ollama completely from the Windows Taskbar system tray (right-click Ollama icon -> **Quit**) and relaunch it from the Start Menu for the changes to take effect.

#### Step 2: Enforce Context Limits via Modelfile
Never run raw models with unlimited context. Create tailored lightweight model definitions:

```dockerfile
# Modelfile for safe local execution on 8GB RAM
FROM qwen2.5:1.5b

# Enforce strict 2048 context window (caps KV cache at ~120MB)
PARAMETER num_ctx 2048

# Tune CPU thread concurrency to physical cores (avoid thread context switching)
PARAMETER num_thread 4

# Deterministic sampling for security evaluation
PARAMETER temperature 0.1
PARAMETER top_p 0.9
```

Build and run the constrained model:
```powershell
ollama create qwen2.5-safe -f ./Modelfile
ollama run qwen2.5-safe
```

---

## 3. Free-Tier Cloud LLM APIs (100% Zero-Cost)

For complex reasoning tasks, vulnerability analysis, large-context document analysis, and comprehensive red-teaming evals that exceed the capacity of local 1.5B/3B models, students and engineers should offload compute to 100% free cloud API tiers without paying for GPU instances.

### 3.1 Cloud Free Tier Comparison Matrix

| Provider & API | Model ID | Rate Limits (Free Tier) | Context Window | Credit Card Required? | Best Use Case |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Google AI Studio** | `gemini-2.0-flash` | **15 RPM / 1M TPM / 1,500 RPD** | 1,048,576 tokens | **No** | Frontier reasoning, large document analysis, code audit |
| **Google AI Studio** | `gemini-2.0-flash-lite` | **30 RPM / 1M TPM / 1,500 RPD** | 1,048,576 tokens | **No** | High-throughput security scans & batch evals |
| **Google AI Studio** | `gemini-1.5-flash` | **15 RPM / 1M TPM / 1,500 RPD** | 1,048,576 tokens | **No** | Production-proven stable baseline |
| **Groq Cloud** | `llama-3.3-70b-versatile` / `llama-3.1-8b-instant` | **30 RPM / 12k–30k TPM / 14,400 RPD** | 128,000 tokens | **No** | Ultra-low latency (<500ms) agent tool calling & fuzzing |
| **OpenRouter** | `meta-llama/llama-3.3-70b-instruct:free` | ~20 RPM / Dynamic quota | 131,072 tokens | **No** | Independent cross-model evaluation & prompt testing |
| **OpenRouter** | `openrouter/free` (Dynamic Router) | Automatic fallback across free models | Variable | **No** | Zero-downtime evaluation pipelines |
| **Hugging Face** | Serverless Inference API | Rate-limited per IP/Token | Model dependent | **No** | Open-source embedding & small classification models |

### 3.2 Dual-Engine Hybrid Architecture

To maximize local hardware efficiency while maintaining frontier-level security capabilities:
1. **Tier 1 (Local SLM - `qwen2.5:1.5b` via Ollama):**
   - Offline development, unit testing, schema validation, quick regex/sanitization checks.
   - Zero network latency, works without internet connection, zero privacy leakage.
2. **Tier 2 (Free Cloud API - Gemini 2.0 Flash / Groq Llama 3.3 70B):**
   - Complex adversarial evaluation, automated threat modeling, deep code reviews, generating multi-turn jailbreak attempts.
   - 100% offloaded compute; memory footprint on the local 8GB machine is merely an HTTP request/response (<5MB RAM).

---

## 4. Development Environment Architecture on 8GB Host

To maintain system responsiveness, every tool in the local software stack must be chosen for low memory footprint and high CPU efficiency.

### 4.1 Python Toolchain: `uv` vs. Standard `venv` / `pip`

Traditional Python packaging (`pip`, `poetry`, `conda`) is memory-intensive. `pip` dependency resolution on complex dependency graphs can allocate 300MB–600MB of RAM during install steps.

**The Standard: `uv` (Astral)**
- Written in Rust; memory footprint during dependency resolution is **< 25 MB RAM**.
- 10x to 100x faster execution than pip.
- Uses content-addressable global storage with hard links, preventing duplicate library copies from consuming the 512GB SSD.

#### Setup Script for `uv` on Windows
```powershell
# Install uv via official standalone installer
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Create optimized virtual environment with Python 3.12
uv venv .venv --python 3.12

# Activate virtual environment
.venv\Scripts\Activate.ps1

# Install core defensive AI toolchain with minimal memory overhead
uv pip install fastapi uvicorn pydantic fastembed sqlite-vec google-genai httpx pytest
```

### 4.2 In-Process Local Embeddings: `fastembed` vs. `sentence-transformers`

Building Retrieval-Augmented Generation (RAG) systems or security log analyzers requires vector embeddings.

| Feature | `sentence-transformers` | `fastembed` (Qdrant) | Advantage for 8GB Host |
| :--- | :--- | :--- | :--- |
| **Core Dependency** | PyTorch (`torch`, ~2.5GB disk) | ONNX Runtime (`onnxruntime`, ~120MB disk) | Saves 2.3GB SSD storage |
| **RAM Footprint (Inference)** | **800 MB – 2,200 MB** | **150 MB – 300 MB** | **Saves ~1.5 GB physical RAM** |
| **Quantization** | FP32 standard | INT8 Quantized by default | Optimized for CPU SIMD / AVX2 |
| **Default Model** | `all-MiniLM-L6-v2` | `BAAI/bge-small-en-v1.5` | SOTA retrieval accuracy with 384 dims |

#### Minimal FastEmbed Code Example
```python
from fastembed import TextEmbedding

# Loads INT8 ONNX model with <200MB resident RAM footprint
embedding_model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")

documents = [
    "DROP TABLE students; -- SQL Injection attack",
    "Normal query: fetch student report card for ID 1042"
]

embeddings = list(embedding_model.embed(documents))
print(f"Generated {len(embeddings)} vectors with dimension {len(embeddings[0])}")
```

### 4.3 Database Architecture: SQLite with WAL vs. Dockerized PostgreSQL

A common architectural trap for junior engineers is running Docker Desktop with PostgreSQL for local development.

#### Why Docker Desktop is Fatal on 8GB RAM Windows:
1. Docker Desktop on Windows runs atop the Windows Subsystem for Linux (WSL2 / `vmmem.exe`).
2. WSL2 by default reserves **50% of total system RAM** (4.0 GB out of 8.0 GB).
3. The Docker engine daemon, containerd, and a PostgreSQL container consume an additional 400MB–800MB.
4. Total idle footprint of Dockerized Postgres: **2.0 GB – 4.5 GB RAM**, leaving virtually zero headroom for Python or local LLMs.

#### The Zero-Overhead Solution: SQLite with WAL & `sqlite-vec`
SQLite runs **in-process** inside the Python application. It requires no background server, zero containerization overhead, and operates with a resident memory footprint of **15 MB – 40 MB**.

By configuring **WAL mode (Write-Ahead Logging)**, SQLite achieves:
- Concurrent non-blocking reads during active writes.
- High write throughput on NVMe SSDs.
- Protection against corruption on unexpected system shutdown.

Combined with **`sqlite-vec`**, it provides full vector similarity search in C without needing Milvus, Qdrant, or ChromaDB servers.

#### Production-Grade SQLite Initialization (`database.py`)
```python
import sqlite3
import sqlite_vec

def get_db_connection(db_path: str = "app.db") -> sqlite3.Connection:
    conn = sqlite3.connect(db_path, timeout=10.0)
    
    # Enable Write-Ahead Logging for high-concurrency reads/writes
    conn.execute("PRAGMA journal_mode = WAL;")
    
    # Synchronous NORMAL ensures safety with near-zero disk commit latency in WAL mode
    conn.execute("PRAGMA synchronous = NORMAL;")
    
    # Set cache size to 32MB (-32000 KiB) for responsive queries without RAM bloat
    conn.execute("PRAGMA cache_size = -32000;")
    
    # Store temporary tables and indices in RAM
    conn.execute("PRAGMA temp_store = MEMORY;")
    
    # Retry on busy writes up to 5000ms
    conn.execute("PRAGMA busy_timeout = 5000;")
    
    # Enforce foreign key constraints
    conn.execute("PRAGMA foreign_keys = ON;")
    
    # Load in-process vector search extension
    conn.enable_load_extension(True)
    sqlite_vec.load(conn)
    conn.enable_load_extension(False)
    
    return conn
```

### 4.4 Backend Optimization: FastAPI & Uvicorn Memory Tuning

When hosting defensive security proxies, guardrails, or API endpoints:
- **Run a single worker**: Never use `--workers 4`. In Python, multi-worker architectures fork separate OS processes, duplicating resident memory (e.g., 4 × 200MB = 800MB). A single async worker handles thousands of requests per second on modern hardware with ~80MB RAM.
- **Run command**:
  ```powershell
  uv run uvicorn app.main:app --host 127.0.0.1 --port 8000 --workers 1 --loop asyncio --no-access-log
  ```
- **Stream model completions**: Avoid accumulating giant string payloads in memory; stream chunks directly to clients using `StreamingResponse`.

---

## 5. Host OS Optimization & Safeguards

To prevent unexpected memory spikes from triggering hard crashes:

### 5.1 Configure Windows Pagefile (Virtual Memory)
Ensure Windows has a dedicated, fast swap file on the NVMe SSD:
1. Press `Win + R`, type `sysdm.cpl`, press Enter.
2. Go to **Advanced** tab -> **Performance Settings** -> **Advanced** tab -> **Virtual Memory (Change)**.
3. Uncheck *Automatically manage paging file size for all drives*.
4. Select `C:` (NVMe SSD), select **Custom size**:
   - Initial size: `8192 MB` (8 GB)
   - Maximum size: `16384 MB` (16 GB)
5. Click **Set**, then **OK**, and restart Windows.
*Purpose: Provides a guaranteed cushion against catastrophic OOM crashes if an unexpected memory spike occurs.*

### 5.2 Tune VS Code Memory Consumption
Add the following to VS Code `settings.json`:
```json
{
  "search.followSymlinks": false,
  "files.watcherExclude": {
    "**/.git/objects/**": true,
    "**/.git/subtree-cache/**": true,
    "**/node_modules/**": true,
    "**/.venv/**": true,
    "**/__pycache__/**": true
  },
  "typescript.disableAutomaticTypeAcquisition": true,
  "telemetry.telemetryLevel": "off"
}
```

---

## 6. End-to-End Verification Runbook

To verify that the complete 0-cost, low-memory development runtime is operational:

### Step 1: Healthcheck Ollama Local SLM
```powershell
# Verify Ollama service runs locally and test prompt
curl http://127.0.0.1:11434/api/generate -d '{
  "model": "qwen2.5:1.5b",
  "prompt": "Respond with: SYSTEM OPERATIONAL",
  "stream": false,
  "options": { "num_ctx": 512 }
}'
```

### Step 2: Test In-Process Vector Search (`test_vector_db.py`)
```python
import sqlite3
import sqlite_vec
import numpy as np

conn = sqlite3.connect(":memory:")
conn.enable_load_extension(True)
sqlite_vec.load(conn)
conn.enable_load_extension(False)

conn.execute("CREATE VIRTUAL TABLE vec_items USING vec0(id INTEGER PRIMARY KEY, vector FLOAT[4]);")
conn.execute("INSERT INTO vec_items(id, vector) VALUES (1, ?)", [sqlite_vec.serialize_float32([0.1, 0.2, 0.3, 0.4])])
conn.execute("INSERT INTO vec_items(id, vector) VALUES (2, ?)", [sqlite_vec.serialize_float32([0.9, 0.8, 0.7, 0.6])])

query = sqlite_vec.serialize_float32([0.1, 0.2, 0.3, 0.45])
cursor = conn.execute("SELECT id, distance FROM vec_items WHERE vector MATCH ? AND k = 1", [query])
row = cursor.fetchone()
print(f"Nearest Match ID: {row[0]}, Distance: {row[1]:.4f}")
assert row[0] == 1, "Vector match verification failed!"
print("In-process SQLite Vector Database Verified Successfully!")
```

### Step 3: Test Gemini 2.0 Flash Free Tier Connection
```python
import os
from google import genai

# GEMINI_API_KEY obtained 100% free from https://aistudio.google.com/
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="Confirm AI AppSec testbed connectivity. Reply in 1 sentence."
)
print("Gemini Cloud API Response:", response.text)
```

---

## 7. Primary Source Citations & References

1. **Ollama Documentation & Server Settings**:
   - Ollama FAQ & Environment Variables: [https://github.com/ollama/ollama/blob/main/docs/faq.md](https://github.com/ollama/ollama/blob/main/docs/faq.md)
   - Ollama Modelfile Reference: [https://github.com/ollama/ollama/blob/main/docs/modelfile.md](https://github.com/ollama/ollama/blob/main/docs/modelfile.md)
2. **Google AI Studio API Rate Limits & Free Tier**:
   - Google AI Studio Documentation: [https://ai.google.dev/pricing](https://ai.google.dev/pricing)
   - Gemini API Rate Limits Guide: [https://ai.google.dev/gemini-api/docs/models/gemini](https://ai.google.dev/gemini-api/docs/models/gemini)
3. **Groq Cloud API Documentation**:
   - Groq Cloud Limits & Pricing: [https://console.groq.com/docs/rate-limits](https://console.groq.com/docs/rate-limits)
4. **OpenRouter Documentation**:
   - Free Models Catalog: [https://openrouter.ai/models?max_price=0](https://openrouter.ai/models?max_price=0)
5. **SQLite Architecture & WAL Mode**:
   - SQLite Write-Ahead Logging: [https://www.sqlite.org/wal.html](https://www.sqlite.org/wal.html)
   - SQLite Pragma Configuration: [https://www.sqlite.org/pragma.html](https://www.sqlite.org/pragma.html)
6. **sqlite-vec Library**:
   - Alex Garcia, `sqlite-vec` Documentation: [https://github.com/asg017/sqlite-vec](https://github.com/asg017/sqlite-vec)
7. **FastEmbed (Qdrant)**:
   - FastEmbed ONNX Runtime Integration: [https://github.com/qdrant/fastembed](https://github.com/qdrant/fastembed)
8. **Astral `uv` Packaging**:
   - `uv` Documentation & Benchmarks: [https://docs.astral.sh/uv/](https://docs.astral.sh/uv/)
