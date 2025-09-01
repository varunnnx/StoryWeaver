# app/llm_client.py
import os
from typing import Dict, Any, Optional, Tuple, List, Union
import httpx


class LLMClient:
    def __init__(self, provider: str, model: str, api_key: str):
        self.provider = provider
        self.model = model
        self.api_key = api_key

    @classmethod
    def from_env(cls) -> "LLMClient":
        provider = os.getenv("PROVIDER", "openrouter").lower()
        model = os.getenv("MODEL", "openai/gpt-4o-mini")
        api_key = None

        if provider == "openrouter":
            api_key = os.getenv("OPENROUTER_API_KEY")
            if not api_key:
                raise RuntimeError("OPENROUTER_API_KEY is not set")
        elif provider == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise RuntimeError("OPENAI_API_KEY is not set")
        else:
            raise RuntimeError(f"Unsupported PROVIDER: {provider}")

        return cls(provider=provider, model=model, api_key=api_key)

    async def chat_complete(
        self, 
        prompt_or_messages: Union[str, List[Dict[str, str]]], 
        temperature: float = 0.8, 
        max_tokens: int = 700
    ) -> Tuple[str, Dict[str, Any]]:
        """
        Accepts either:
        - A raw string prompt (auto-wrapped into [{"role": "user", "content": "..."}])
        - A list of messages [{"role": "system"/"user"/"assistant", "content": "..."}]
        """

        if isinstance(prompt_or_messages, str):
            messages = [{"role": "user", "content": prompt_or_messages}]
        else:
            messages = prompt_or_messages

        if self.provider == "openrouter":
            return await self._chat_openrouter(messages, temperature, max_tokens)
        elif self.provider == "openai":
            return await self._chat_openai(messages, temperature, max_tokens)
        else:
            raise RuntimeError(f"Unsupported provider {self.provider}")

    async def _chat_openrouter(self, messages, temperature, max_tokens) -> Tuple[str, Dict[str, Any]]:
        url = "https://openrouter.ai/api/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "HTTP-Referer": os.getenv("APP_PUBLIC_URL", "http://localhost"),
            "X-Title": os.getenv("APP_NAME", "StoryWeaver (Dev)"),
        }
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        async with httpx.AsyncClient(timeout=60) as client:
            r = await client.post(url, headers=headers, json=payload)
            r.raise_for_status()
            data = r.json()
        content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
        usage = data.get("usage", {})
        stop_reason = data.get("choices", [{}])[0].get("finish_reason")
        return content, {"usage": usage, "stop_reason": stop_reason}

    async def _chat_openai(self, messages, temperature, max_tokens) -> Tuple[str, Dict[str, Any]]:
        url = "https://api.openai.com/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        async with httpx.AsyncClient(timeout=60) as client:
            r = await client.post(url, headers=headers, json=payload)
            r.raise_for_status()
            data = r.json()
        content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
        usage = data.get("usage", {})
        stop_reason = data.get("choices", [{}])[0].get("finish_reason")
        return content, {"usage": usage, "stop_reason": stop_reason}
