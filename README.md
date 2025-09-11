# AI Portfolio + Chatbot (Streamlit + Groq)

A personal portfolio built with Streamlit featuring About, Skills, Projects, Experience, and a chatbot that answers questions about the portfolio using Groq models.

## Setup

1. Create/activate virtual environment (optional)

```bash
python -m venv env
./env/Scripts/activate
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Set your Groq API key

- Create an account and API key at `https://console.groq.com`
- Set the environment variable (PowerShell):

```bash
$env:GROQ_API_KEY="your_api_key_here"
```

- Or for bash:

```bash
export GROQ_API_KEY="your_api_key_here"
```

## Run

```bash
streamlit run main.py
```

## Customize

- Update social links, contact info, and content in `main.py`.
- Change the default model in the sidebar model selector.

## Notes

- The chatbot uses the portfolio content embedded into the system prompt as its knowledge base.
- Models suggested: `llama-3.1-8b-instant` (fast), `llama-3.1-70b-versatile` (stronger).
