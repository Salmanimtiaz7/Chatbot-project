# Quick Start Guide

Get the MTBC Employee Handbook Chatbot up and running in minutes!

## Prerequisites

- **Python 3.8 or higher** - [Download](https://www.python.org/downloads/)
- **Internet connection** (for first-time setup)
- ~1 GB free disk space

## Installation (5 minutes)

### Option 1: Automatic Setup (Recommended)

```bash
# Navigate to the ChatBot directory
cd ChatBot

# Run the setup script
python setup.py
```

This will:
- ✓ Create a virtual environment
- ✓ Install all dependencies
- ✓ Verify the installation

### Option 2: Manual Setup

```bash
# Navigate to ChatBot directory
cd ChatBot

# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Running the Chatbot

### Method 1: Web Interface (Recommended for first-time users)

```bash
streamlit run streamlit_app.py
```

Then:
- Open browser to `http://localhost:8501`
- Start asking questions!

### Method 2: Command Line Interface

```bash
python chatbot.py
```

Then start typing questions. Type `exit` to quit.

### Method 3: Test First

Before running, test the installation:

```bash
python test_chatbot.py
```

Expected output:
```
✓ All tests passed! Chatbot is ready to use.
```

## First Time Using the Chatbot?

### On First Run
- **Initial loading time**: 30-60 seconds (building embeddings index)
- **Subsequent queries**: < 2 seconds per question
- This is normal! The first run is one-time only.

### Example Questions

Try these to test the chatbot:

1. "What is the maternity leave policy?"
2. "How much casual leave do I get?"
3. "What are the work timings?"
4. "What is the bonus structure?"
5. "How do I resign?"
6. "What is the COLA allowance?"
7. "What conduct rules should I follow?"

## Troubleshooting

### Issue: "Command not found: python"
**Solution**: Make sure Python is installed and added to PATH
```bash
# Check Python installation
python --version
```

### Issue: "ModuleNotFoundError"
**Solution**: Make sure virtual environment is activated and requirements installed
```bash
# Windows
venv\Scripts\activate

# macOS/Linux  
source venv/bin/activate

pip install -r requirements.txt
```

### Issue: "streamlit command not found"
**Solution**: Make sure requirements are installed in the active environment
```bash
pip install streamlit==1.28.1
```

### Issue: Slow first run
**Solution**: This is normal. The system is building the embedding index.
- First run: 30-60 seconds
- Subsequent runs: < 2 seconds

### Issue: Port 8501 already in use (for Streamlit)
**Solution**: Use a different port
```bash
streamlit run streamlit_app.py --server.port 8502
```

## File Structure

```
ChatBot/
├── chatbot.py              ← CLI version
├── streamlit_app.py        ← Web UI version
├── retriever.py            ← Search engine
├── handbook_data.py        ← Handbook content
├── config.py               ← Settings
├── test_chatbot.py         ← Tests
├── setup.py                ← Auto-setup script
├── requirements.txt        ← Dependencies
├── README.md               ← Full documentation
└── QUICKSTART.md          ← This file
```

## Getting Help

### Check Handbook Topics

The chatbot can answer about:

- **Employment**: Hiring, probation, resignation, termination
- **Leave**: Casual, earned, medical, maternity, marriage, bereavement
- **Benefits**: Provident Fund, dental, food, transport, salon
- **Work**: Schedules, timings, attendance, office conduct
- **Salary**: Bonus, allowances, deductions, increment
- **Security**: Data protection, confidentiality, IT policies
- **Discipline**: Warnings, procedures, conduct rules

### Common Questions

**Q: How many days of leave do I get?**
A: Ask "How many casual leave days do employees get?" for specifics.

**Q: What is my salary?**
A: The chatbot covers salary policies but not individual payroll. Contact Finance for specific amounts.

**Q: Can the chatbot answer other questions?**
A: Currently focused on handbook policies. For other HR questions, contact the HR department.

## Performance

| Metric | Value |
|--------|-------|
| First run | 30-60 seconds |
| Typical query | < 2 seconds |
| Memory usage | ~500 MB |
| Accuracy | ~85-90% for handbook topics |

## Tips for Better Results

1. **Be specific**: "What is maternity leave?" vs "Tell me about leave"
2. **Use keywords**: Include words from the handbook (e.g., "policy", "eligible", "days")
3. **Ask one thing**: "What are work timings?" instead of "Tell me everything"
4. **Ask clearly**: Full sentences work better than single words

## Exiting the Chatbot

### CLI Mode
```bash
Type: exit
Or: quit
Or: Ctrl+C
```

### Web Interface
- Just close the browser tab
- Or press Ctrl+C in terminal

## Next Steps

- ✓ Setup complete!
- [ ] Run the chatbot
- [ ] Test with sample questions
- [ ] Share with colleagues!

## Feedback

Found issues or have suggestions? Let the IT team know:
- Email HR for handbook questions
- Email IT for technical issues

---

**Need more help?** See README.md for detailed documentation.

**Ready to start?** Run:
```bash
streamlit run streamlit_app.py
```
