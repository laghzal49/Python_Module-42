import importlib.util
import sys

dependencies = ["pandas", "numpy", "matplotlib"]

def check_dependencies():
    print("LOADING STATUS: Loading programs...")
    for lib in dependencies:
        spec = importlib.util.find_spec(lib)
        
        if spec is None:
            print(f"[ERROR] {lib} is missing.")
            print(f"Please install it using: pip install {lib} or 'poetry add {lib}'")
        else:
            module = importlib.import_module(lib)
            version = getattr(module, '__version__', 'unknown')
            print(f"[OK] {lib} ({version}) loaded successfully.")

if __name__ == '__main__':
    try:
        check_dependencies()
    except Exception as e:
        print(f"Critical failure: {e}")
        sys.exit(1)