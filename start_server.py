"""
Quick Start Script for Ultimate Hackathon Winner
"""
import os
import sys

print("=" * 60)
print("  🏆 ULTIMATE HACKATHON WINNER - STARTING SERVER 🏆")
print("=" * 60)
print()

# Check dependencies
print("✓ Checking dependencies...")
try:
    import flask
    import flask_socketio
    import flask_cors
    import jwt
    print("✓ All dependencies installed!")
except ImportError as e:
    print(f"❌ Missing dependency: {e}")
    print("Installing dependencies...")
    os.system("pip install -r requirements.txt")

print()
print("✓ Starting Flask server...")
print()
print("🌐 Server will be available at:")
print("   http://localhost:5000")
print("   http://127.0.0.1:5000")
print()
print("Press CTRL+C to stop the server")
print("=" * 60)
print()

# Import and run the app
from app import app, socketio

if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000, allow_unsafe_werkzeug=True)
