#!/usr/bin/env python3
"""
SpectraGenius Pro Development Server
Run this file to start the FastAPI application
"""

import uvicorn
import sys
from pathlib import Path

# Add app directory to path
sys.path.insert(0, str(Path(__file__).parent))

if __name__ == "__main__":
    print("=" * 70)
    print("🚀 SpectraGenius Pro v2.0.0 - Development Server")
    print("=" * 70)
    print("\n📡 Starting FastAPI application...")
    print("🌐 Web Interface: http://localhost:8000")
    print("📚 API Documentation: http://localhost:8000/docs")
    print("🔄 Hot Reload: Enabled")
    print("\n⌨️  Press CTRL+C to stop\n")
    print("=" * 70 + "\n")

    uvicorn.run(
        "app.main:app", host="0.0.0.0", port=8000, reload=True, log_level="info"
    )
