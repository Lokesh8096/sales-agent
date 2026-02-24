# Sales Agent Streamlit App

Minimal Streamlit app for an ElevenLabs sales agent.

## Folder structure

```text
sales_agent/
|-- app.py
|-- requirements.txt
|-- .env.example
|-- README.md
`-- src/
    |-- __init__.py
    `-- config.py
```

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create `.env` in the project root:
   ```bash
   AGENT_ID=your_real_agent_id
   ```
4. Run the app:
   ```bash
   streamlit run app.py
   ```

## Notes

- `AGENT_ID` is read from Streamlit secrets first, then `.env`.
- UI is plain and simple.
- User clicks `Open Agent` button to start communication with the agent.
