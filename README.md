# Secure Local AI Inference

A small learning project to understand how AI models can be run **locally**
with basic execution guarantees like offline usage, stateless behavior,
and container isolation.

This project is **not** about building a powerful AI model.
It is about understanding **how AI systems actually run**.

---

## Overview

Most AI applications today rely on cloud APIs.
In this project, I explored how to:

- Run an AI model fully on a local machine
- Avoid storing prompts or outputs
- Control execution using Docker instead of application logic
- Understand trade-offs between security and usability

The goal was learning and clarity, not production readiness.

---

## What this project demonstrates

- Local AI inference using a lightweight model (GPT-2)
- Stateless execution (no memory between runs)
- Offline-capable execution once the model is downloaded
- Running inference inside a Docker container
- Basic container-level restrictions for isolation

---

## What this project is NOT

This project does **not** aim to:

- Build a smart or large AI model
- Provide chat history or memory
- Offer authentication or multi-user access
- Act as a production-ready security solution

It is a learning-focused system exploration.

---

## Architecture (High Level)

Input (CLI / Web UI)  
→ Inference Engine (Python)  
→ Local Model (GPT-2)  
→ Output  
→ Process exits (no data stored)

All enforcement (read-only filesystem, offline mode, isolation)
is handled at the container level where possible.

---

## Execution Modes

### 1. CLI / Batch Mode (Maximum Isolation)

- Can run with no network access
- Read-only filesystem
- No data persistence

Used to understand strict offline execution.

---

### 2. Web UI Mode (Local Interaction)

- Accessible via `localhost`
- Uses loopback networking only
- Avoids storing any input or output

This mode exists for easier interaction and demos.

---

## Model Choice

GPT-2 is used because it is lightweight and suitable for local execution
on limited hardware.

The system is **model-agnostic** in design.
The focus of this project is execution behavior, not model intelligence.

---

## Setup & Model Download

The GPT-2 model files are **not included** in this repository
to keep it lightweight.

If you want to run the project locally, you need to download the model once.

---

### Step 1: Create a Python virtual environment
bash
python -m venv venv
Activate it:
Windows
venv\Scripts\activate
Linux / macOS
source venv/bin/activate

### Step 2: Install dependencies
pip install -r requirements.txt

### Step 3: Download the GPT-2 model locally
Run the following script:
python download_model.py
This will download GPT-2 from Hugging Face and save it under:
models/gpt2/
The model is downloaded once and reused for future runs.

### Step 4: Run using CLI
python cli/main.py "Explain what a for loop does"

### Step 5: Run using Docker (Web UI)
docker build -t secure-ai .
docker run -p 127.0.0.1:8000:8000 secure-ai

Then open in browser:
http://localhost:8000

### Offline Usage Note

Once the model is downloaded, the system can be run fully offline.
No internet connection is required for inference.

This project focuses on understanding execution behavior,
not model performance.

### Why this project exists

While learning AI, I realized I understood models more than systems.
This project helped me understand:

How programs use memory
What “offline” actually means
Why isolation matters
Why trade-offs are unavoidable in real systems

### Closing Note

This project reflects my learning process as a student exploring
backend systems and local AI execution.
It prioritizes clarity and correctness over features or performance.