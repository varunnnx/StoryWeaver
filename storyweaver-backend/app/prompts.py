# app/prompts.py

"""
Centralized reusable prompt templates for StoryWeaver.
Supports multiple modes: storytelling, poems, summaries, roleplay, etc.
"""

from typing import List, Dict

# Base system instructions (keeps AI consistent)
SYSTEM_PROMPT = """You are StoryWeaver, a creative AI assistant that helps users
generate stories, poems, summaries, and roleplays. Always respond in an engaging
and human-like tone, balancing creativity with clarity. If the user input is vague,
ask clarifying questions before generating content."""

# Story prompt template
def story_prompt(theme: str, characters: str, style: str, length: str) -> List[Dict[str, str]]:
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"""
Write a {length} story.
Theme: {theme}
Characters: {characters}
Writing style: {style}

Make it immersive, emotional, and engaging.
"""},
    ]

# Poem prompt template
def poem_prompt(topic: str, mood: str, style: str) -> List[Dict[str, str]]:
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"""
Write a {style} poem about "{topic}".
Mood: {mood}.
Make it unique and beautiful.
"""},
    ]

# Summary prompt template
def summary_prompt(text: str, tone: str = "concise") -> List[Dict[str, str]]:
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"""
Summarize the following text in a {tone} way:
{text}
"""},
    ]

# Roleplay prompt template
def roleplay_prompt(character: str, setting: str, style: str = "casual") -> List[Dict[str, str]]:
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"""
Let's roleplay. You are "{character}" in the setting "{setting}".
Respond in {style} dialogue only, and stay in character.
"""},
    ]

# Default chat mode (for general Q&A)
def chat_prompt(message: str) -> List[Dict[str, str]]:
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": message},
    ]
