"""
Configuration settings for the chatbot
"""

# Retrieval settings
RETRIEVAL_TOP_K = 3
SIMILARITY_THRESHOLD = 0.3

# Embedding model
EMBEDDING_MODEL = 'all-MiniLM-L6-v2'

# UI Settings
STREAMLIT_THEME = "light"
MAX_CONTEXT_LENGTH = 500

# Test questions for verification
TEST_QUESTIONS = [
    "What is the maternity leave policy?",
    "How many days of casual leave do employees get?",
    "What are the work timings?",
    "What is the bonus policy?",
    "What should I do if I want to resign?",
    "What is the Non-Disclosure Agreement?",
    "How much is the COLA allowance?",
    "What are the disciplinary procedures?",
]

# Handbook topics for help
HANDBOOK_TOPICS = [
    "Leave policies",
    "Benefits and services",
    "Work schedules",
    "Conduct and discipline",
    "Salary and bonuses",
    "Employment terms",
    "Security policies",
    "IT policies",
    "Provident Fund",
    "Resignation and termination"
]
