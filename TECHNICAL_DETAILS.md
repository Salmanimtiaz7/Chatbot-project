# MTBC Employee Handbook Chatbot - Complete Technical Guide

## 📋 Table of Contents
1. [System Architecture](#system-architecture)
2. [Backend Components](#backend-components)
3. [Frontend Components](#frontend-components)
4. [Data Flow](#data-flow)
5. [Requirements](#requirements)
6. [Complete Setup Process](#complete-setup-process)
7. [How to Run](#how-to-run)
8. [Troubleshooting](#troubleshooting)

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACES                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────────┐              ┌──────────────────┐          │
│  │  Web UI (Streamlit)            │  CLI Interface    │          │
│  │  - Beautiful GUI  │            │  - Text-based     │          │
│  │  - Chat history   │            │  - Quick access   │          │
│  │  - Styled UI      │            │  - Simple I/O     │          │
│  └──────────────────┘              └──────────────────┘          │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER (chatbot.py)                │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  EmployeeHandbookChatbot Class                                   │
│  - Question parsing                                              │
│  - Response formatting                                           │
│  - Error handling                                                │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    CORE LOGIC (retriever.py)                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  HandbookRetriever Class (RAG Engine)                            │
│  ├─ Embeddings: sentence-transformers (all-MiniLM-L6-v2)       │
│  ├─ Vector DB: FAISS (IndexFlatL2)                              │
│  └─ Search: Semantic Similarity Matching                         │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DATA LAYER (handbook_data.py)                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  Handbook Content (50+ Sections)                                 │
│  - Employment policies                                           │
│  - Leave policies (15+ types)                                    │
│  - Salary & benefits                                             │
│  - Conduct rules                                                 │
│  - IT/Security policies                                          │
│  - Employee services                                             │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

---

## Backend Components

### 1. **Core Retrieval Engine** (`retriever.py`)

**Purpose**: Implements RAG (Retrieval-Augmented Generation) to find relevant handbook sections

```python
Class: HandbookRetriever
├── __init__()           # Initialize embedding model & FAISS index
├── _build_index()       # Create vector embeddings & index
├── retrieve()           # Find top-k similar sections
└── get_context()        # Format results for display
```

**Key Functions**:
```
retrieve(query, top_k=3)
├─ Input: "What is maternity leave?"
├─ Process:
│  ├─ Encode query to embedding vector
│  ├─ Search FAISS index for similar vectors
│  └─ Retrieve top_k chunks with similarity scores
└─ Output: List of relevant handbook sections
```

**Technology Stack**:
- **sentence-transformers**: Converts text to 384-dimension embeddings
- **FAISS**: Fast similarity search (L2 distance)
- **NumPy**: Vector operations

### 2. **Data Management** (`handbook_data.py`)

**Purpose**: Stores and manages handbook content

```python
HANDBOOK_CONTENT
├─ 550+ lines of policy text
├─ 50+ sections covering all policies
└─ Organized by topic

get_handbook_chunks()
├─ Splits content into 500-char chunks
├─ Creates ~100+ chunks
└─ Returns list for indexing
```

**Coverage**:
- Employment & Organization (10 sections)
- Discipline & Conduct (8 sections)
- Work Schedules (12 sections)
- Leave & Time Off (15 sections)
- Salary & Benefits (12 sections)
- Employee Services (10 sections)
- Security Policies (5 sections)

### 3. **Application Logic** (`chatbot.py`)

**Purpose**: Core chatbot logic and CLI interface

```python
Class: EmployeeHandbookChatbot
├── __init__()              # Initialize retriever
├── answer_question()       # Process & answer questions
└── chat_interactive()      # CLI conversation loop
```

**Processing Flow**:
```
User Input
  ↓
Retrieve relevant sections (retriever.retrieve())
  ↓
Check relevance score (> 0.3)
  ↓
Format response
  ↓
Display to user
```

### 4. **Configuration** (`config.py`)

**Purpose**: Centralized settings

```python
RETRIEVAL_TOP_K = 3              # Number of sections to retrieve
SIMILARITY_THRESHOLD = 0.3       # Minimum relevance score
EMBEDDING_MODEL = 'all-MiniLM-L6-v2'  # Model name
MAX_CONTEXT_LENGTH = 500         # Max chars per section
TEST_QUESTIONS = [...]           # For testing
HANDBOOK_TOPICS = [...]          # For help
```

---

## Frontend Components

### 1. **Web UI** (`streamlit_app.py`)

**Technology**: Streamlit (Python web framework)

**Features**:
```
┌─────────────────────────────────────────┐
│     MTBC Employee Handbook Chatbot      │  ← Page Title
├─────────────────────────────────────────┤
│ Ask questions about employee policies   │  ← Description
├─────────────────────────────────────────┤
│                                         │
│  Previous messages displayed here       │  ← Chat History
│  (alternates between user & chatbot)    │
│                                         │
│  ┌──────────────────────────────────┐  │
│  │ Ask a question...                │  │  ← Input Field
│  └──────────────────────────────────┘  │
│         ┌─────────┐                     │  ← Ask Button
│         │   Ask   │                     │
│         └─────────┘                     │
│                                         │
├─────────────────────────────────────────┤
│ SIDEBAR:                                │
│ • About section                         │
│ • Tips for asking                       │
│ • Clear history button                  │
└─────────────────────────────────────────┘
```

**Components**:
```python
st.set_page_config()        # Page settings
st.title()                  # Title
st.markdown()              # Description
st.chat_message()          # Message display
st.text_input()            # Question input
st.button()                # Ask button
st.sidebar.info()          # Sidebar help
st.spinner()               # Loading indicator
```

**Session Management**:
```python
st.session_state['retriever']  # Loaded on first run
st.session_state['messages']   # Chat history
```

### 2. **CLI Interface** (`chatbot.py`)

**Features**:
```
============================================================
MTBC Employee Handbook Chatbot
============================================================

Ask any questions about MTBC employee policies and benefits.
Type 'exit' or 'quit' to end the conversation.

You: What is maternity leave?

Chatbot: Based on the MTBC Employee Handbook...
[Retrieved sections displayed]

You: exit

Thank you for using MTBC Employee Handbook Chatbot. Goodbye!
```

**Input/Output**:
- Text-based interaction
- Real-time response
- Simple error handling

### 3. **Interactive Launcher** (`launcher.py`)

**Menu System**:
```
========================================
MTBC Employee Handbook Chatbot Launcher
========================================

1. Web Interface (Streamlit)
2. Command Line Interface (CLI)
3. Run Tests
4. Setup / Install Dependencies
5. View Documentation
6. Exit
```

---

## Data Flow

### Complete Query Processing Pipeline

```
┌─ USER ASKS QUESTION ──────────────────────────────────────┐
│                                                             │
│  Example: "What is the maternity leave policy?"           │
└──────────────────────┬──────────────────────────────────────┘
                       ▼
┌─ QUESTION GOES TO FRONTEND ───────────────────────────────┐
│                                                             │
│  (Streamlit UI or CLI)                                    │
│  Question stored in session/buffer                        │
└──────────────────────┬──────────────────────────────────────┘
                       ▼
┌─ APPLICATION LAYER (chatbot.py) ──────────────────────────┐
│                                                             │
│  1. Question received: "What is maternity leave?"         │
│  2. Call: retriever.retrieve(question, top_k=3)           │
└──────────────────────┬──────────────────────────────────────┘
                       ▼
┌─ RETRIEVER PROCESSES (retriever.py) ──────────────────────┐
│                                                             │
│  Step 1: ENCODE QUESTION                                  │
│  ├─ Input: "What is maternity leave?"                     │
│  ├─ Model: sentence-transformers (all-MiniLM-L6-v2)      │
│  └─ Output: 384-dim embedding vector [0.23, 0.45, ...]   │
│                                                             │
│  Step 2: VECTOR SEARCH                                    │
│  ├─ Search in FAISS index                                 │
│  ├─ Compare with all handbook embeddings                  │
│  ├─ Calculate L2 distance                                 │
│  └─ Get top 3 closest matches                             │
│                                                             │
│  Step 3: RETRIEVE CHUNKS                                  │
│  ├─ "40 days paid for female employees..."               │
│  ├─ "Can resume after period..."                         │
│  └─ "Excess over 40 days unpaid..."                       │
│                                                             │
│  Step 4: SCORE RESULTS                                    │
│  ├─ Chunk 1: Similarity = 0.92 ✓ (High)                  │
│  ├─ Chunk 2: Similarity = 0.87 ✓ (High)                  │
│  └─ Chunk 3: Similarity = 0.45 ✓ (Medium)                │
└──────────────────────┬──────────────────────────────────────┘
                       ▼
┌─ APPLICATION FORMATS RESPONSE ────────────────────────────┐
│                                                             │
│  answer_question(question)                                │
│  ├─ Get results from retriever                            │
│  ├─ Filter by threshold (0.3)                             │
│  ├─ Format with headers                                   │
│  └─ Prepare for display                                   │
└──────────────────────┬──────────────────────────────────────┘
                       ▼
┌─ SEND TO FRONTEND FOR DISPLAY ────────────────────────────┐
│                                                             │
│  Web UI (Streamlit):                                      │
│  ├─ Display in chat message                               │
│  ├─ Add to session history                                │
│  └─ Format with markdown                                  │
│                                                             │
│  CLI:                                                      │
│  ├─ Print to console                                      │
│  └─ Wait for next question                                │
└─ USER SEES ANSWER ───────────────────────────────────────┘
```

---

## Requirements

### System Requirements
- **OS**: Windows, macOS, or Linux
- **Python**: 3.8 or higher
- **RAM**: 2GB minimum (4GB recommended)
- **Disk Space**: 1GB for installation
- **Internet**: Required for first-time setup only

### Python Dependencies

```
langchain==0.1.10           # NLP framework
langchain-community==0.0.28 # Additional tools
sentence-transformers==2.2.2 # Embeddings model (~22MB download)
faiss-cpu==1.7.4            # Vector search
numpy==1.24.3               # Math operations
PyPDF2==3.0.1               # PDF parsing (future use)
requests==2.31.0            # HTTP requests
python-dotenv==1.0.0        # Environment variables
streamlit==1.28.1           # Web UI
```

**Total Size**: ~500MB after installation
**Download Time**: 3-5 minutes (depends on internet speed)

---

## Complete Setup Process

### Step 1: Verify System Requirements

```powershell
# Check Python version (should be 3.8+)
python --version

# Check disk space
Get-Volume

# Check RAM
Get-ComputerInfo | Select-Object CsPhysicalMemory
```

### Step 2: Navigate to Project

```powershell
cd "C:\Users\salmanimtiaz\Desktop\ChatBot"
```

### Step 3: Create Virtual Environment

```powershell
# Create isolated Python environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# You should see (venv) in your terminal prompt
```

### Step 4: Install Dependencies

```powershell
# Upgrade pip first
python -m pip install --upgrade pip

# Install from requirements.txt
pip install -r requirements.txt

# Verify installation
pip list
```

### Step 5: Verify Installation

```powershell
# Run test suite
python test_chatbot.py
```

**Expected Output**:
```
============================================================
MTBC Employee Handbook Chatbot - System Test
============================================================

Import Check...
  ✓ numpy
  ✓ faiss
  ✓ sentence-transformers
  ✓ streamlit
✓ All imports successful!

Testing handbook data loading...
  ✓ Loaded 100 handbook chunks

Testing retriever...
  Initializing retriever (this may take 30-60 seconds...)
  ✓ Retriever initialized
  ✓ Retrieved 3 results

Testing chatbot with sample questions...
  Question 1: What is maternity leave?
  ✓ Best match score: 0.892

============================================================
Test Summary
============================================================
Import Check........................... ✓ PASS
Data Loading.......................... ✓ PASS
Retriever System...................... ✓ PASS
Sample Questions...................... ✓ PASS

✓ All tests passed! Chatbot is ready to use.
============================================================
```

---

## How to Run

### Method 1: Windows Batch File (Easiest)

```powershell
# Double-click this file or run:
run.bat

# Menu appears:
# 1. Web Interface (Streamlit)
# 2. CLI
# 3. Run Tests
# 4. Setup
# 5. Documentation
# 6. Exit

# Choose option 1 or 2
```

### Method 2: Using Launcher Script

```powershell
# Make sure virtual environment is activated
venv\Scripts\activate

# Run launcher
python launcher.py
```

### Method 3: Direct CLI Mode

```powershell
# Activate environment
venv\Scripts\activate

# Run CLI chatbot
python chatbot.py

# Example interaction:
# ============================================================
# MTBC Employee Handbook Chatbot
# ============================================================
#
# Ask any questions about MTBC employee policies and benefits.
# Type 'exit' or 'quit' to end the conversation.
#
# You: What is maternity leave?
#
# Chatbot: Based on the MTBC Employee Handbook:
#
# [Section 1]
# Maternity Leave:
# - 40 days paid for female employees
# - Can resume after period...
#
# You: exit
#
# Thank you for using MTBC Employee Handbook Chatbot. Goodbye!
```

### Method 4: Web Interface (Recommended)

```powershell
# Activate environment
venv\Scripts\activate

# Run Streamlit app
streamlit run streamlit_app.py

# Browser opens at http://localhost:8501
# Beautiful web interface loads
```

**First Run Note**: The retriever takes 30-60 seconds to build the embedding index on first run. This is normal and happens only once.

---

## Running Process - Step by Step

### For First-Time Users

```
1. Open PowerShell
2. Navigate to project:
   cd C:\Users\salmanimtiaz\Desktop\ChatBot

3. Run batch file:
   .\run.bat

4. Choose option 1 (Web Interface)
   → Browser opens automatically

5. Wait for "Handbook loaded successfully"

6. Type your question:
   "What is the leave policy?"

7. Read the answer retrieved from handbook

8. Continue asking or close the app
```

### For Experienced Users

```powershell
# Quick setup (one-time)
cd ChatBot
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Run web UI
streamlit run streamlit_app.py

# OR run CLI
python chatbot.py
```

---

## Terminal Output Examples

### CLI Startup
```
Loading handbook data...
Building embeddings index...
Encoding passages: 100%|████████| 100/100 [00:45<00:00, 0.45s/it]
Index built with 100 chunks
✓ Chatbot ready!

============================================================
MTBC Employee Handbook Chatbot
============================================================

Ask any questions about MTBC employee policies and benefits.
Type 'exit' or 'quit' to end the conversation.

You: _
```

### CLI Query Response
```
You: What are work timings?

Chatbot: Based on the MTBC Employee Handbook:

--- Relevant Section 1 ---
Work Schedule:
MTBC BAGH establishes 48-hour weekly schedule, accommodating
personal commitments and organizational needs.

--- Relevant Section 2 ---
Working Days:
- Need prior written approval from Team Leader/Manager to come
  early or stay late
- One person from respective shift/team must be designated as
  in-charge during stay

You: _
```

### Web UI Startup (Streamlit)
```
Collecting download history...
Collecting delta...
Collecting media...

  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501

  For better performance, install watchdog to enable
  file change detection when running the app in a script.
```

---

## Troubleshooting

### Issue 1: "Python not found"
```powershell
# Solution: Add Python to PATH
# Install Python again from https://www.python.org/
# Check "Add Python to PATH" during installation
python --version  # Test
```

### Issue 2: "pip is not recognized"
```powershell
# Solution: Use Python module
python -m pip install -r requirements.txt
```

### Issue 3: "venv\Scripts\activate not found"
```powershell
# Solution: Create new virtual environment
python -m venv venv
venv\Scripts\activate
```

### Issue 4: "ModuleNotFoundError: No module named 'faiss'"
```powershell
# Solution: Reinstall requirements in active environment
venv\Scripts\activate
pip install --upgrade -r requirements.txt
```

### Issue 5: "Port 8501 already in use" (for Streamlit)
```powershell
# Solution: Use different port
streamlit run streamlit_app.py --server.port 8502
```

### Issue 6: Slow first run
```
This is NORMAL! First run builds the embedding index (30-60 seconds).
Subsequent queries will be fast (< 2 seconds).
```

### Issue 7: "SSL certificate error"
```powershell
# Solution: Upgrade certificates
pip install --upgrade certifi

# Or disable SSL verification (not recommended)
pip install -r requirements.txt --trusted-host pypi.org --trusted-host files.pythonhosted.org
```

---

## Performance Metrics

| Metric | Value |
|--------|-------|
| First Run (Index Build) | 30-60 seconds |
| Typical Query Response | < 2 seconds |
| Memory Usage | ~500 MB |
| Disk Space Required | 1 GB |
| Python Version | 3.8+ |
| Supported OS | Windows, macOS, Linux |

---

## File Structure Diagram

```
ChatBot/
│
├── BACKEND (Core Logic)
│   ├── retriever.py              # RAG search engine
│   ├── handbook_data.py          # Handbook content (data)
│   ├── chatbot.py                # Application logic
│   └── config.py                 # Configuration
│
├── FRONTEND (User Interfaces)
│   ├── streamlit_app.py          # Web UI
│   ├── launcher.py               # Interactive menu
│   └── chatbot.py                # CLI mode
│
├── SETUP & UTILITIES
│   ├── setup.py                  # Auto-setup script
│   ├── test_chatbot.py           # Test suite
│   ├── run.bat                   # Windows launcher
│   ├── run.sh                    # Unix launcher
│   └── requirements.txt          # Dependencies
│
└── DOCUMENTATION
    ├── README.md                 # Full documentation
    ├── QUICKSTART.md             # Quick start guide
    ├── PROJECT_SUMMARY.md        # Project overview
    └── TECHNICAL_DETAILS.md      # This file
```

---

## Summary

**BACKEND** processes questions through:
1. Embedding generation
2. FAISS vector search
3. Relevance ranking
4. Response formatting

**FRONTEND** presents to users through:
1. Streamlit web UI (rich interface)
2. CLI (quick text-based)
3. Interactive launcher (menu system)

**TO RUN**:
- Windows: Double-click `run.bat`
- Terminal: `streamlit run streamlit_app.py` or `python chatbot.py`
- Manual: `venv\Scripts\activate` then run either of above

**TIME TO START**: 5 minutes setup + 30-60 seconds first run = ~6 minutes total

---

**Ready to run?** Execute: `.\run.bat`
