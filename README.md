# MTBC Employee Handbook Chatbot

An AI-powered chatbot that answers questions about MTBC BAGH Private Limited's Employee Handbook using Retrieval-Augmented Generation (RAG) technology.

## Features

✨ **Intelligent Question Answering**
- Semantic search through the entire employee handbook
- Context-aware responses from relevant policy sections
- Handles various questions about:
  - Leave policies and benefits
  - Salary, bonuses, and financial benefits
  - Work schedules and conduct rules
  - Employment terms and termination
  - Security and IT policies
  - And more!

🚀 **Multiple Interfaces**
- Interactive CLI (command-line)
- Web interface (Streamlit)
- Easy to extend with API layer

## Technology Stack

- **Embeddings**: sentence-transformers (all-MiniLM-L6-v2)
- **Vector Database**: FAISS (Facebook AI Similarity Search)
- **Web Framework**: Streamlit
- **Language**: Python 3.8+

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Steps

1. **Clone/Navigate to the project directory**
   ```bash
   cd ChatBot
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate
   
   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   This will install:
   - sentence-transformers: For text embeddings
   - faiss-cpu: For semantic search
   - streamlit: For web interface
   - And other required packages

## Usage

### Option 1: Interactive CLI Chatbot

Run the command-line chatbot:

```bash
python chatbot.py
```

Then start asking questions:
```
You: What are the maternity leave benefits?
Chatbot: Based on the MTBC Employee Handbook...
```

Type `exit` or `quit` to end the chat.

### Option 2: Web Interface (Streamlit)

Run the Streamlit web app:

```bash
streamlit run streamlit_app.py
```

The app will open in your browser at `http://localhost:8501`

Features:
- Clean, user-friendly interface
- Chat history
- Sidebar with tips and information
- Real-time response

## Project Structure

```
ChatBot/
├── chatbot.py              # CLI chatbot interface
├── streamlit_app.py        # Web interface
├── retriever.py            # RAG retrieval system
├── handbook_data.py        # Employee handbook content
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## How It Works

1. **Data Preparation**: Handbook content is split into chunks and stored in `handbook_data.py`

2. **Embedding Generation**: Each chunk is converted to vector embeddings using sentence-transformers

3. **Indexing**: Embeddings are indexed using FAISS for fast similarity search

4. **Query Processing**: User questions are embedded and matched against the handbook

5. **Response Generation**: Relevant sections are retrieved and formatted for the user

## Extending the Chatbot

### Adding LLM-based Responses

To use an LLM (like OpenAI GPT) for better answers:

```python
import openai

def answer_with_llm(question, context):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are an HR assistant for MTBC."},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}
        ]
    )
    return response.choices[0].message.content
```

### Adding PDF Upload

Extend the app to parse new handbook PDFs:

```python
from PyPDF2 import PdfReader

def extract_from_pdf(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text
```

### Adding Database Storage

Store interactions for improvement:

```python
import sqlite3

def log_query(question, answer):
    conn = sqlite3.connect('chatbot.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO queries (question, answer) VALUES (?, ?)", 
                   (question, answer))
    conn.commit()
```

## Configuration

### Tuning Parameters

Edit `retriever.py` to adjust:

```python
# Number of chunks to retrieve
top_k = 3

# Minimum similarity score threshold
min_score = 0.3

# Embedding model
model_name = 'all-MiniLM-L6-v2'
```

## Troubleshooting

### "ModuleNotFoundError" when running

Make sure you've activated the virtual environment and installed requirements:
```bash
pip install -r requirements.txt
```

### Slow response on first run

The first run builds the embedding index. Subsequent queries will be faster.

### Streamlit connection errors

Try specifying the server address:
```bash
streamlit run streamlit_app.py --server.address localhost
```

## Performance

- **Indexing Time**: ~30-60 seconds (one-time)
- **Query Response**: < 2 seconds
- **Memory Usage**: ~500 MB
- **Scalability**: Handles 100+ policy documents

## Limitations

- Responses are based on retrieved sections; not generative AI
- Accuracy depends on handbook chunk relevance
- Requires exact policy documentation for best results

## Future Enhancements

- [ ] Integration with OpenAI/Claude for better responses
- [ ] Multi-language support
- [ ] Employee feedback loop for improvement
- [ ] REST API endpoint
- [ ] Mobile app
- [ ] Policy update tracking
- [ ] Advanced filtering by department/policy type

## License

Internal use only - MTBC BAGH Private Limited

## Support

For issues or questions about the chatbot, please contact the HR or IT department.

---

**Version**: 1.0  
**Last Updated**: 2024  
**Maintained by**: Development Team
"# Chatbot-project" 
