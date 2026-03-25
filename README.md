# 🧠 VIKRANT AI - Local AI API System

A self-contained, production-ready **Flask-based AI API server** powered by Hugging Face Transformers with **lazy loading** for optimal performance and memory efficiency.

---

## 📦 Repository

👉 https://github.com/vikrant-project/free-ai

---

## 🚀 Overview

**VIKRANT AI** is a lightweight local AI backend that allows you to:

* Run an AI model **locally (offline capable after download)**
* Expose it as a **REST API**
* Log conversations and requests
* Scale or upgrade models easily

---

## ⚡ Key Features

* 🧠 Local AI inference (no external API required)
* ⚡ Lazy model loading (fast startup, load on demand)
* 🔄 Automatic module installer
* 📊 Request logging + stats tracking
* 🧾 JSON-based data persistence
* 🔌 REST API (Flask)
* 🖥️ CPU/GPU auto-detection
* 🔧 Easy model upgrade support

---

## 🏗️ Architecture

```id="arch1"
Client → Flask API → VIKRANT Engine → HuggingFace Model
                     ↓
                 Data Manager → JSON Storage
```

---

## ⚙️ Requirements

* Python 3.8+
* pip

Dependencies (auto-installed by script):

* flask
* requests
* torch
* transformers
* accelerate

---

## ▶️ How to Run

### 1. Clone Repository

```bash id="run1"
git clone ttps://github.com/vikrant-project/free-ai
cd free-ai
```

---

### 2. Run the Server

```bash id="run2"
python3 soul.py
```

---

### 3. Server Output

```id="run3"
Server: http://0.0.0.0:5000
Model loads on first /ask request (lazy loading)
```

---

### 4. Send Request (API)

```bash id="run4"
curl -X POST http://localhost:5000/ask \
-H "Content-Type: application/json" \
-d '{"prompt": "What is AI?"}'
```

---

### 5. Example Response

```json id="run5"
{
  "response": "AI is the simulation of human intelligence in machines...",
  "processing_time_ms": 842.21
}
```

---

## 🔌 API Endpoints

### 🔹 POST `/ask`

Generate AI response

**Request:**

```json id="api1"
{
  "prompt": "Your question"
}
```

**Response:**

```json id="api2"
{
  "response": "AI answer",
  "processing_time_ms": 123
}
```

---

### 🔹 GET `/health`

```bash id="api3"
curl http://localhost:5000/health
```

Returns system status, model, device.

---

### 🔹 GET `/stats`

```bash id="api4"
curl http://localhost:5000/stats
```

Returns:

* total requests
* conversation count
* system metadata

---

## 🧠 Code Explanation

### 1. Auto Module Installer

```python id="code1"
install_VIKRANT_modules()
```

* Checks required libraries
* Installs missing dependencies automatically
* Makes setup beginner-friendly

---

### 2. Lazy Loading System

```python id="code2"
def lazy_load_ml():
```

* Loads `torch` and `transformers` only when needed
* Reduces startup time significantly

---

### 3. AI Engine

```python id="code3"
class VIKRANTEngine:
```

Core responsibilities:

* Model initialization
* Device detection (CPU/GPU)
* Text generation
* Response formatting

---

### 4. Model Pipeline

```python id="code4"
pipeline("text-generation", model="distilgpt2")
```

* Uses Hugging Face Transformers
* Default model: `distilgpt2` (lightweight)
* Supports upgrade to larger models

---

### 5. Data Manager

```python id="code5"
class DataManager:
```

Handles:

* Conversation history
* Request logs
* JSON storage
* Stats tracking

---

### 6. Flask API Layer

```python id="code6"
@app.route('/ask', methods=['POST'])
```

* Receives user input
* Calls AI engine
* Returns structured response

---

## ❓ Why Use VIKRANT AI?

### ✅ Problem

* Cloud AI APIs (like OpenAI) are:

  * Paid 💰
  * Rate-limited 🚫
  * Privacy concerns 🔒

---

### ✅ Solution

VIKRANT AI provides:

* 🧠 Fully local AI processing
* 🔒 Complete data privacy
* ⚡ No API latency
* 💸 Zero cost after setup

---

## 🎯 Importance

* 🧪 Ideal for **AI experimentation**
* 🔐 Useful for **private/local deployments**
* ⚙️ Great for **backend AI integration**
* 🧠 Helps understand **LLM pipelines**

---

## ⚖️ Comparison with Other Tools

| Feature          | VIKRANT AI | OpenAI API | Selenium AI Bots |
| ---------------- | ------------ | ---------- | ---------------- |
| Offline          | ✅ Yes        | ❌ No       | ❌ No             |
| Cost             | ✅ Free       | ❌ Paid     | ⚠️ Medium        |
| Speed            | ✅ Fast       | ⚡ Fast     | ❌ Slow           |
| Privacy          | ✅ Full       | ❌ Limited  | ❌ Limited        |
| Setup Complexity | ⚠️ Medium    | ✅ Easy     | ❌ Hard           |

---

## 🧠 Model Options

| Model          | RAM Required | Performance |
| -------------- | ------------ | ----------- |
| distilgpt2     | ~1GB         | Fast, basic |
| TinyLlama 1.1B | ~4GB         | Balanced    |
| Llama 3 (7B)   | ~16GB        | Advanced    |

---

## 🔥 Advanced Features

* 🔄 Lazy loading architecture
* 🧾 Persistent logging system
* 🧠 Prompt formatting engine
* 🖥️ GPU acceleration support
* 🔌 REST API ready for frontend integration

---

## 🚀 Future Improvements

* 🔁 Streaming responses
* 🌐 Web UI frontend
* 🧠 Chat memory context
* 🔐 Authentication system
* 📦 Docker deployment

---

## ⚠️ Disclaimer

* For **educational and development purposes only**
* Not optimized for production-scale LLM workloads
* Large models require significant hardware

---

## 🙌 Contribution

Pull requests are welcome!

You can:

* Improve model performance
* Add new endpoints
* Optimize memory usage

---

## ⭐ Support

If you like this project:

⭐ Star the repo
🍴 Fork it
🚀 Build something awesome

---

## 👨‍💻 Author

**Vikrant Project**
GitHub: https://github.com/vikrant-project

---

## 🧬 VIKRANT AI Philosophy

> "Run intelligence locally. Own your data. Control your AI."
