# Research Agent

An autonomous research assistant that discovers scientific papers from arXiv, ranks them according to a research profile, analyzes their relevance using a local LLM, stores results in a database, and sends daily summaries through Telegram.

The current target use case is monitoring research topics in condensed matter physics, moiré materials, excitons, and related fields, but the framework can be adapted to other domains.

---

## Features

* 🔎 Automated arXiv paper discovery
* 🧠 Local LLM-based paper analysis
* 📊 Semantic ranking of papers against a research profile
* 💾 Persistent database storage
* 🔁 Avoids re-processing already analyzed papers
* 📱 Telegram notifications
* ⏰ Automatic daily execution with cron

---

## Architecture

```
research-agent/
│
├── logs/
│   ├── cron.log               # Log from cron execution
│   └── research_agent.log     # Execution log
│
├── app/
│   │
│   ├── agents/
│   │   ├── discovery.py       # Finds new papers
│   │   ├── ranking.py         # Ranks papers by relevance
│   │   ├── analyzer.py        # LLM paper analysis
│   │   └── profile.py         # Research profile handling
│   │
│   ├── services/
│   │   ├── arxiv.py           # arXiv API interface
│   │   ├── relevance.py       # 
│   │   ├── scholar.py         # 
│   │   ├── bibtex.py          # 
│   │   ├── paper_embedding.py # 
│   │   ├── embeddings.py      # 
│   │   ├── similarity.py      #
│   │   └── llm.py             # Local LLM interface
│   │
│   ├── notifications/
│   │   ├── telegram.py        # Telegram messaging
│   │   └── formatter.py       # Report formatting
│   │
│   ├── database.py            # Database operations
│   ├── main.py                # Main program
│   ├── config.py              # Configuration setup
│   └── logger.py              # Logging configuration
│
│
├── data/
│   ├── profile.json           # Information about me
│   ├── research.db            # SQL database
│   └── publications.bib       # My publications in bib
│
│
├── run.py                     # Main entry point
├── requirements.txt
└── .env                       # Environment variables
```

---

## Requirements

* Python >= 3.10
* Conda (recommended)
* CUDA-enabled GPU (optional)
* Telegram account
* arXiv access

The agent can also run on CPU, although local LLM inference will be slower.

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd research-agent
```

Create the environment:

```bash
conda create -n research-agent python=3.12
conda activate research-agent
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Local LLM

The agent currently uses Hugging Face Transformers with a local Qwen model.

Example:

```
Qwen/Qwen3-4B
```

The selected model can be changed in:

```
app/services/llm.py
```

The model selection function can be adapted depending on available RAM and GPU memory.

---

## Telegram Setup

### 1. Create a Telegram bot

Open Telegram and contact:

```
@BotFather
```

Create a new bot:

```
/newbot
```

Save the generated token.

---

### 2. Obtain your chat ID

Send a message to your bot.

Then open:

```
https://api.telegram.org/bot<TOKEN>/getUpdates
```

The response contains:

```json
{
  "chat": {
    "id": 123456789
  }
}
```

This value is your chat ID.

---

### 3. Configure environment variables

Create:

```
.env
```

with:

```env
TELEGRAM_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id
```

---

## Running the Agent

Activate the environment:

```bash
conda activate research-agent
```

Run:

```bash
python run.py
```

The agent will:

1. Initialize the database
2. Load the research profile
3. Search arXiv
4. Remove previously processed papers
5. Rank new papers
6. Analyze the most relevant papers
7. Store results
8. Send a Telegram report

---

## Database

The database keeps track of papers already processed.

This prevents the same paper from being analyzed and sent repeatedly.

Typical workflow:

```
arXiv
  |
  v
Discovery
  |
  v
Database check
  |
  v
Ranking
  |
  v
LLM analysis
  |
  v
Telegram report
```

---

## Automated Daily Execution

The recommended method is Linux cron.

Edit cron:

```bash
crontab -e
```

Example: run every day at 08:00:

```cron
0 8 * * * /path/to/python /path/to/research-agent/run.py >> /path/to/research_agent.log 2>&1
```

Example:

```cron
0 8 * * * /home/user/miniconda3/envs/research-agent/bin/python /home/user/research-agent/run.py >> /home/user/research-agent/research_agent.log 2>&1
```

---

## Logging

Logs are stored in:

```
research_agent.log
```

They contain:

* startup information
* discovered papers
* ranking information
* errors
* execution history

---

## Future Improvements

Possible extensions:

* Email notifications
* Web dashboard
* Better paper memory and citation tracking
* Automatic PDF downloading
* Full-text paper analysis
* Multi-agent workflows
* Cloud/VPS deployment
* Docker deployment
* Research trend detection

---

## License

Personal research tool. Adapt and modify freely.
 
