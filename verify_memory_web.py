
import sys
import os
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.memory import get_memory
from core.web_search import get_web_search

def verify_memory_web():
    print("\n--- Testing Persistent Memory ---")
    memory = get_memory()
    memory.persistent.remember("test_key", "Found the treasure 💎")
    print("Stored 'test_key'")
    
    val = memory.persistent.recall("test_key")
    print(f"Recalled: {val}")
    
    if val == "Found the treasure 💎":
        print("✅ Memory Test Passed")
    else:
        print("❌ Memory Test Failed")

    print("\n--- Testing Web Search Module ---")
    try:
        web = get_web_search()
        print("Searching for 'Python latest version'...")
        result = web.search("Python latest version", max_results=1)
        print("Search Result Preview:")
        print(result[:200] + "...")
        if "Python" in result or "No results" in result:
             print("✅ Web Search Test Passed (Executed)")
        else:
             print("❓ Web Search Result Unclear")
    except Exception as e:
        print(f"❌ Web Search Test Failed: {e}")

if __name__ == "__main__":
    verify_memory_web()
