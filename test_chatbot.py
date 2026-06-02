"""
Test script to verify the chatbot is working correctly.
Run this after installation to test all components.
"""

import sys
from config import TEST_QUESTIONS

def test_imports():
    """Test if all required modules can be imported."""
    print("Testing imports...")
    try:
        import numpy
        print("  ✓ numpy")
        import faiss
        print("  ✓ faiss")
        from sentence_transformers import SentenceTransformer
        print("  ✓ sentence-transformers")
        import streamlit
        print("  ✓ streamlit")
        print("✓ All imports successful!\n")
        return True
    except ImportError as e:
        print(f"✗ Import failed: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def test_data_loading():
    """Test if handbook data loads correctly."""
    print("Testing handbook data loading...")
    try:
        from handbook_data import get_handbook_chunks
        chunks = get_handbook_chunks()
        print(f"  ✓ Loaded {len(chunks)} handbook chunks")
        print(f"  ✓ Average chunk size: {sum(len(c) for c in chunks) // len(chunks)} characters")
        return True
    except Exception as e:
        print(f"✗ Data loading failed: {e}")
        return False

def test_retriever():
    """Test the retriever."""
    print("\nTesting retriever...")
    try:
        from retriever import HandbookRetriever
        
        print("  Initializing retriever (this may take 30-60 seconds on first run)...")
        retriever = HandbookRetriever()
        print("  ✓ Retriever initialized")
        
        # Test a simple query
        test_query = "leave policy"
        results = retriever.retrieve(test_query, top_k=3)
        
        if results:
            print(f"  ✓ Retrieved {len(results)} results for test query")
            print(f"  ✓ Top result score: {results[0]['score']:.3f}")
            return True
        else:
            print("  ✗ No results retrieved")
            return False
            
    except Exception as e:
        print(f"✗ Retriever test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_chatbot_questions():
    """Test chatbot with sample questions."""
    print("\nTesting chatbot with sample questions...")
    try:
        from retriever import HandbookRetriever
        
        retriever = HandbookRetriever()
        
        for i, question in enumerate(TEST_QUESTIONS[:3], 1):  # Test first 3 questions
            print(f"\n  Question {i}: {question}")
            results = retriever.retrieve(question, top_k=2)
            
            if results:
                max_score = max(r['score'] for r in results)
                print(f"  ✓ Best match score: {max_score:.3f}")
            else:
                print(f"  ✗ No results found")
        
        return True
        
    except Exception as e:
        print(f"✗ Chatbot test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all tests."""
    print("=" * 60)
    print("MTBC Employee Handbook Chatbot - System Test")
    print("=" * 60 + "\n")
    
    tests = [
        ("Import Check", test_imports),
        ("Data Loading", test_data_loading),
        ("Retriever System", test_retriever),
        ("Sample Questions", test_chatbot_questions),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"✗ {test_name} encountered an error: {e}")
            import traceback
            traceback.print_exc()
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{test_name:.<45} {status}")
    
    all_passed = all(r for _, r in results)
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✓ All tests passed! Chatbot is ready to use.")
        print("\nNext steps:")
        print("  1. CLI mode:      python chatbot.py")
        print("  2. Web UI mode:   streamlit run streamlit_app.py")
    else:
        print("✗ Some tests failed. Please check the errors above.")
        print("\nCommon fixes:")
        print("  - Run: pip install -r requirements.txt")
        print("  - Check Python version (3.8+)")
        print("  - Check internet connection (for downloading models)")
    print("=" * 60)
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
