<div align="center">

# AI Post Creator

**Give it a news topic and it researches the story, checks it, and writes a ready-to-post update for the platform you pick.**

A multi-agent Streamlit app built with CrewAI at a GenAI hackathon.

<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
<img src="https://img.shields.io/badge/CrewAI-agents-1C3C3C?style=for-the-badge" alt="CrewAI">
<img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain">
<img src="https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.11">

</div>

## What it does

**Create Post.** You enter a topic, your audience and the platform (LinkedIn, X, Facebook, Instagram, Medium). Three agents then work in order:

1. **News Retriever** searches the web for recent coverage of the topic.
2. **News Validator** cross-checks the sources and writes a short, accurate summary.
3. **Post Creator** turns that summary into a post in the tone, length and language you asked for.

**Fake News Detector.** Paste a news claim or article and an agent checks it against other sources and explains how believable it is.

```
topic ──> News Retriever ──> News Validator ──> Post Creator ──> post
              (search + scrape)   (fact-check + summary)   (tone, length, platform)
```

## Run it locally

You need Python 3.11, plus keys for [Serper](https://serper.dev) (web search), [Browserless](https://www.browserless.io) (page scraping) and any OpenAI-compatible LLM endpoint.

```bash
git clone https://github.com/muhammadibrahim313/AI-Post-Creator2.git
cd AI-Post-Creator2
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env   # then fill in your keys
streamlit run Home.py
```

`.env` is in `.gitignore`, so your keys stay on your machine.

| Variable | What it is |
|---|---|
| `SERPER_API_KEY` | Google search through Serper |
| `BROWSERLESS_API_KEY` | Fetches page content for the agents to read |
| `USE_CREW` | Optional. `1` uses the three CrewAI agents. Without it the app takes the same steps in two short questions, which fits a free API key |
| `API_KEY` | Key for your LLM provider |
| `API_ENDPOINT` | Base URL of an OpenAI-compatible API (OpenAI, Groq and others) |
| `MODEL` | Model name, for example `llama-3.3-70b-versatile` on Groq |

## Project layout

```
Home.py                   landing page
pages/create_post.py      topic to post, three-agent crew
pages/fake_news_detector.py
direct.py                 the same steps in two short questions (the default)
agents.py                 agent roles and the shared LLM
tasks.py                  what each agent is asked to do
tools/                    Serper search and Browserless scraping tools
```

## Team

Built together by M Ibrahim Qasmi, Musawenkosi Sibeko, Yashwanth Doraswamy, Hassan Mehmood, Manjunatha Rathod, Muhammad Bilal, Ali Usama and Koyelia Ghosh Roy. The original hackathon repo is [bilal77511/genai_hack](https://github.com/bilal77511/genai_hack).

## Contact

Open an issue, or reach me on [LinkedIn](https://www.linkedin.com/in/ibrahimqasmi313/) or [Kaggle](https://www.kaggle.com/ibrahimqasimi).
