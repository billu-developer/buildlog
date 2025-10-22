"""
Simple launcher for BuildLog app.
Run this file to start the application.
"""
import sys
import os

# Add src directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, 'src')
sys.path.insert(0, src_dir)

# Import and run the app
try:
    from buildlog.app import BuildLogApp
    
    if __name__ == '__main__':
        print("🔥 Starting BuildLog...")
        app = BuildLogApp()
        app.main_loop()
        
except Exception as e:
    print(f"❌ Error starting app: {e}")
    print("Make sure you have installed: pip install toga")
    import traceback
    traceback.print_exc()
