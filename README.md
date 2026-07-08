# Database_ChatBot_Using_Groq_LLM

A Streamlit app that lets you query a SQL database (SQLite or MySQL) using plain English. A LangChain SQL Agent powered by Groq's Llama 3.3 70B interprets your question, writes and runs the SQL, and returns a natural language answer.

## Setup

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Get a free Groq API key at [console.groq.com](https://console.groq.com).

If using SQLite, make sure a `student.db` file is in the project folder.

## Run

```bash
streamlit run sql.py
```

Opens at `http://localhost:8501`.

## Usage

1. Pick **SQLite** or **MySQL** in the sidebar (MySQL needs host, username, password, DB name).
2. Enter your **Groq API key** in the sidebar.
3. Ask a question in the chat box, e.g.:
   - "How many students are there?"
   - "Which student has the highest marks?"
   - "Average marks by class?"
4. Watch the agent's steps live, then see the final answer.
5. Use **"Clear message history"** to reset the chat.

## Tech Stack

Streamlit • LangChain / langchain-community • langchain-groq • SQLAlchemy • mysql-connector-python • python-dotenv
