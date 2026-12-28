"""The same steps as the agents (search, check, write), but in two short questions.

The three agents send so much text back and forth that a free API key runs into its limit. Set USE_CREW=1 to use them anyway.
"""
import os

import requests
from openai import OpenAI

USE_CREW = os.getenv("USE_CREW") == "1"


def ask(system, prompt):
    client = OpenAI(api_key=os.getenv("API_KEY"), base_url=os.getenv("API_ENDPOINT"), timeout=60)
    answer = client.chat.completions.create(
        model=os.getenv("MODEL"), temperature=0.5, max_tokens=3000,
        messages=[{"role": "system", "content": system}, {"role": "user", "content": prompt}],
    )
    text = answer.choices[0].message.content
    if not text:
        raise ValueError("The AI returned an empty answer")
    return text.strip()


def search(query, count=6):
    """News results as short lines, or an empty text when the search is not available."""
    try:
        reply = requests.post(
            "https://google.serper.dev/news", timeout=15, json={"q": query[:300], "num": count},
            headers={"X-API-KEY": os.getenv("SERPER_API_KEY", ""), "Content-Type": "application/json"},
        )
        reply.raise_for_status()
        return "\n".join(f"- {n.get('title')} ({n.get('source')}, {n.get('date')}): {n.get('snippet')} {n.get('link')}" for n in reply.json().get("news", [])[:count])
    except Exception:
        return ""


NO_SOURCES = "No search results are available. Use only well-known general facts, give no exact numbers, quotes or dates, and name no sources."


def write_post(topic, audience, platform, tone="", length="", language="English", emojis=False, special=""):
    news = search(topic)
    facts = ask(
        "You are a careful news researcher and fact-checker.",
        f"Topic: {topic}\n\nSearch results:\n{news or NO_SOURCES}\n\nList the 5 most useful points that these results support. Leave out what only one weak source says. Keep the links.",
    )
    return ask(
        "You write engaging, honest social media posts in Markdown. Never invent facts, numbers or quotes.",
        f"""Write a post for {platform}.
Audience: {audience}
Tone: {tone or 'fitting for the platform and audience'}
Length: {length or 'usual for the platform'}
Language: {language}
Emojis: {'yes, a few' if emojis else 'none'}
Wishes: {special or 'none'}

Checked points:
{facts}

Start with a strong first line, end with a clear call to action and fitting hashtags. Return only the post.""",
    )


def check_news(text):
    news = search(text)
    return ask(
        "You are a careful fact-checker. You say openly what cannot be confirmed.",
        f"""Check this news text:
{text[:6000]}

Search results to compare with:
{news or NO_SOURCES}

Answer in Markdown with: how believable it is in percent, what supports it, what speaks against it, warning signs, the sources used, and advice for readers.""",
    )
