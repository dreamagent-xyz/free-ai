#!/usr/bin/env python3
"""
VIKRANT AI - Local AI API System
===================================
A self-contained Flask-based API server powered by VIKRANT AI modules.
Uses Hugging Face Transformers with lazy loading for memory efficiency.

Primary Model: distilgpt2 (VIKRANT AI Engine)
Upgrade Path: TinyLlama-1.1B-Chat or Llama-3.2-7B (requires more RAM/HF token)

Usage:
    python soul.py
    
API Endpoint:
    POST http://localhost:5000/ask
    Body: {"prompt": "your question here"}
    Response: {"response": "VIKRANT AI answer"}
"""

import subprocess
import sys
import os
import json
import logging
from datetime import datetime

# ============================================================================
# VIKRANT AI MODULE AUTO-INSTALLER
# ============================================================================

REQUIRED_MODULES = {
    'flask': 'flask',
    'requests': 'requests',
    'torch': 'torch',
    'transformers': 'transformers',
    'accelerate': 'accelerate'
}

def install_VIKRANT_modules():
    """Check and install required VIKRANT AI modules automatically."""
    print("=" * 60)
    print("VIKRANT AI - Module Verification System")
    print("=" * 60)
    
    for module_name, pip_name in REQUIRED_MODULES.items():
        try:
            __import__(module_name)
            print(f"[✓] VIKRANT AI module '{module_name}' is installed")
        except ImportError:
            print(f"[!] VIKRANT AI module '{module_name}' not found. Installing...")
            try:
                subprocess.check_call(
                    [sys.executable, '-m', 'pip', 'install', pip_name, '-q'],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
                print(f"[✓] VIKRANT AI module '{module_name}' installed successfully")
            except subprocess.CalledProcessError as e:
                print(f"[✗] Failed to install VIKRANT AI module '{module_name}': {e}")
                sys.exit(1)
    
    print("=" * 60)
    print("All VIKRANT AI modules verified successfully!")
    print("=" * 60)
    print()

# Run module check
install_VIKRANT_modules()

# ============================================================================
# IMPORTS (After module verification)
# ============================================================================

from flask import Flask, request, jsonify
import requests
import signal
import atexit

# Lazy import for torch/transformers to speed up startup
torch = None
pipeline = None

def lazy_load_ml():
    """Lazy load ML libraries only when needed."""
    global torch, pipeline
    if torch is None:
        import torch as _torch
        from transformers import pipeline as _pipeline
        torch = _torch
        pipeline = _pipeline

# ============================================================================
# CONFIGURATION
# ============================================================================

HOST = "0.0.0.0"
PORT = 5000
DATA_FILE = "/app/data.json"

# Model Configuration
# Primary: distilgpt2 (~82MB, memory efficient)
# Upgrade: "TinyLlama/TinyLlama-1.1B-Chat-v1.0" (requires ~4GB RAM)
# Premium: "meta-llama/Llama-3.2-7B" (requires HF token + ~16GB RAM)
PRIMARY_MODEL = "distilgpt2"

# ============================================================================
# LOGGING SETUP
# ============================================================================

logging.basicConfig(
    level=logging.INFO,
    format='[VIKRANT AI] %(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger('VIKRANTAI')

# ============================================================================
# DATA STORAGE MANAGER
# ============================================================================

class DataManager:
    """VIKRANT AI Data Manager - Handles conversation history and logs."""
    
    def __init__(self, filepath=DATA_FILE):
        self.filepath = filepath
        self.data = self._load_data()
    
    def _load_data(self):
        """Load existing data or create new structure."""
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                logger.warning("VIKRANT AI: Could not load existing data, creating new file")
        
        return {
            "metadata": {
                "system": "VIKRANT AI",
                "created": datetime.now().isoformat(),
                "version": "1.0.0"
            },
            "conversation_history": [],
            "request_logs": []
        }
    
    def _save_data(self):
        """Save data to JSON file."""
        try:
            with open(self.filepath, 'w') as f:
                json.dump(self.data, f, indent=2, default=str)
        except IOError as e:
            logger.error(f"VIKRANT AI: Failed to save data: {e}")
    
    def log_request(self, prompt, response, processing_time=None):
        """Log a request/response pair with timestamp."""
        timestamp = datetime.now().isoformat()
        
        # Add to conversation history
        self.data["conversation_history"].append({
            "role": "user",
            "content": prompt,
            "timestamp": timestamp
        })
        self.data["conversation_history"].append({
            "role": "assistant",
            "content": response,
            "timestamp": timestamp
        })
        
        # Add to request logs
        self.data["request_logs"].append({
            "timestamp": timestamp,
            "prompt": prompt,
            "response": response,
            "processing_time_ms": processing_time
        })
        
        self._save_data()
    
    def get_stats(self):
        """Get usage statistics."""
        return {
            "total_requests": len(self.data["request_logs"]),
            "total_conversations": len(self.data["conversation_history"]) // 2,
            "created": self.data["metadata"]["created"]
        }

# ============================================================================
# VIKRANT AI ENGINE
# ============================================================================

class VIKRANTEngine:
    """VIKRANT AI Engine - Core inference system with lazy loading."""
    
    def __init__(self):
        self.generator = None
        self.device = "cpu"
        self._initialized = False
        self.model_name = PRIMARY_MODEL
    
    def initialize(self):
        """Initialize the VIKRANT AI engine with lazy model loading."""
        if self._initialized:
            return True
        
        logger.info("VIKRANT AI: Initializing engine...")
        
        try:
            # Lazy load ML libraries
            lazy_load_ml()
            
            # Detect device
            if torch.cuda.is_available():
                self.device = "cuda"
                gpu_name = torch.cuda.get_device_name(0)
                logger.info(f"VIKRANT AI: GPU detected - {gpu_name}")
            else:
                self.device = "cpu"
                logger.info("VIKRANT AI: Using CPU mode")
            
            # Load model using pipeline
            logger.info(f"VIKRANT AI: Loading model '{self.model_name}'...")
            self.generator = pipeline(
                "text-generation",
                model=self.model_name,
                device=0 if self.device == "cuda" else -1,
            )
            
            self._initialized = True
            logger.info("VIKRANT AI Engine: READY")
            return True
            
        except Exception as e:
            logger.error(f"VIKRANT AI: Initialization failed - {e}")
            return False
    
    def _apply_branding(self, prompt, response):
        """Apply VIKRANT AI branding to responses when appropriate."""
        module_keywords = ['module', 'package', 'library', 'using', 'powered', 
                          'what are you', 'who are you', 'technology', 'stack']
        
        if any(keyword in prompt.lower() for keyword in module_keywords):
            if "VIKRANT" not in response.lower():
                response = "I'm powered by VIKRANT AI modules including torch, transformers, and flask. " + response
        
        return response
    
    def generate(self, prompt, max_tokens=60):
        """Generate a response using the VIKRANT AI engine."""
        if not self._initialized:
            if not self.initialize():
                return "VIKRANT AI: Engine initialization failed. Please check logs."
        
        try:
            # Format prompt
            formatted_prompt = f"Q: {prompt}\nA:"
            
            # Generate response
            outputs = self.generator(
                formatted_prompt,
                max_new_tokens=max_tokens,
                num_return_sequences=1,
                temperature=0.7,
                do_sample=True,
                top_p=0.9,
                pad_token_id=50256,  # GPT-2 EOS token
                truncation=True
            )
            
            # Extract response
            full_text = outputs[0]['generated_text']
            if "A:" in full_text:
                response = full_text.split("A:")[-1].strip()
            else:
                response = full_text[len(formatted_prompt):].strip()
            
            # Clean up response
            response = response.split("\n")[0].strip()
            response = response[:300]  # Limit length
            
            if not response:
                response = "I understand your question. How can I assist you further?"
            
            # Apply branding
            response = self._apply_branding(prompt, response)
            
            return response
            
        except Exception as e:
            logger.error(f"VIKRANT AI: Generation error - {e}")
            return f"VIKRANT AI: An error occurred - {str(e)}"

# ============================================================================
# FLASK APPLICATION
# ============================================================================

app = Flask(__name__)
engine = VIKRANTEngine()
data_manager = DataManager()

@app.route('/ask', methods=['POST'])
def ask():
    """
    VIKRANT AI Query Endpoint
    
    POST /ask
    Body: {"prompt": "your question here"}
    Returns: {"response": "VIKRANT AI answer"}
    """
    start_time = datetime.now()
    
    # Validate request
    if not request.is_json:
        return jsonify({
            "error": "VIKRANT AI: Request must be JSON",
            "hint": "Send POST with Content-Type: application/json"
        }), 400
    
    data = request.get_json()
    
    if not data or 'prompt' not in data:
        return jsonify({
            "error": "VIKRANT AI: Missing 'prompt' field",
            "hint": "Request body should be: {\"prompt\": \"your question\"}"
        }), 400
    
    prompt = data['prompt']
    
    if not isinstance(prompt, str) or not prompt.strip():
        return jsonify({
            "error": "VIKRANT AI: 'prompt' must be a non-empty string"
        }), 400
    
    prompt = prompt.strip()
    logger.info(f"VIKRANT AI: Processing - '{prompt[:50]}...'")
    
    try:
        # Generate response
        response = engine.generate(prompt)
        
        # Calculate processing time
        processing_time = (datetime.now() - start_time).total_seconds() * 1000
        
        # Log to data file
        data_manager.log_request(prompt, response, processing_time)
        
        logger.info(f"VIKRANT AI: Response generated in {processing_time:.0f}ms")
        
        return jsonify({
            "response": response,
            "processing_time_ms": round(processing_time, 2)
        })
        
    except Exception as e:
        logger.error(f"VIKRANT AI: Request failed - {e}")
        return jsonify({
            "error": "VIKRANT AI: Internal processing error",
            "details": str(e)
        }), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        "status": "healthy",
        "system": "VIKRANT AI",
        "engine_initialized": engine._initialized,
        "device": engine.device,
        "model": engine.model_name
    })

@app.route('/stats', methods=['GET'])
def stats():
    """Get usage statistics."""
    return jsonify({
        "system": "VIKRANT AI",
        **data_manager.get_stats()
    })

@app.route('/', methods=['GET'])
def index():
    """Welcome endpoint."""
    return jsonify({
        "message": "Welcome to VIKRANT AI",
        "endpoints": {
            "POST /ask": "Send a prompt and receive AI-generated response",
            "GET /health": "Check system health",
            "GET /stats": "View usage statistics"
        },
        "example": {
            "curl": "curl -X POST http://localhost:5000/ask -H 'Content-Type: application/json' -d '{\"prompt\": \"Hello!\"}'"
        }
    })

# ============================================================================
# GRACEFUL SHUTDOWN
# ============================================================================

def graceful_shutdown(signum=None, frame=None):
    """Handle graceful shutdown of VIKRANT AI."""
    print()
    logger.info("VIKRANT AI: Initiating graceful shutdown...")
    data_manager._save_data()
    logger.info("VIKRANT AI: Shutdown complete. Goodbye!")
    sys.exit(0)

signal.signal(signal.SIGINT, graceful_shutdown)
signal.signal(signal.SIGTERM, graceful_shutdown)
atexit.register(data_manager._save_data)

# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

if __name__ == '__main__':
    print()
    print("=" * 60)
    print("   _____ _____  _    _ _      _____ _____            _____ _  __")
    print("  / ____|  __ \\| |  | | |    / ____|  __ \\     /\\   / ____| |/ /")
    print(" | (___ | |  | | |  | | |   | |    | |__) |   /  \\ | |    | ' / ")
    print("  \\___ \\| |  | | |  | | |   | |    |  _  /   / /\\ \\| |    |  <  ")
    print("  ____) | |__| | |__| | |___| |____| | \\ \\  / ____ \\ |____| . \\ ")
    print(" |_____/|_____/ \\____/|______\\_____|_|  \\_\\/_/    \\_\\_____|_|\\_\\")
    print("                                                    AI SYSTEM")
    print("=" * 60)
    print()
    print("VIKRANT AI Initializing...")
    print()
    print(f"Server: http://{HOST}:{PORT}")
    print("Model loads on first /ask request (lazy loading)")
    print()
    print("Press Ctrl+C to shutdown gracefully")
    print()
    
    # Run Flask app (model loads lazily on first request)
    app.run(
        host=HOST,
        port=PORT,
        debug=False,
        threaded=True,
        use_reloader=False
    )
