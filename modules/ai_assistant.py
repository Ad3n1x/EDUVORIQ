"""Provider-backed EDUVORIQ chatbot with Groq/Gemini fallback."""

import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from config.assistant_prompt import EDUVORIQ_SYSTEM_PROMPT


class AIAssistant:
    """Small stateless-provider client; chat history is kept in the current session."""

    def __init__(self, role=None, school_name=None, language="English"):
        self.role = role or "Not supplied"
        self.school_name = school_name or "Not supplied"
        self.language = language or "English"
        self.history = []

    def _system_prompt(self):
        return (
            EDUVORIQ_SYSTEM_PROMPT
            + "\n\nSESSION DETAILS\n"
            + "Current role: " + str(self.role) + "\n"
            + "Active school: " + str(self.school_name) + "\n"
            + "Preferred response language: " + str(self.language)
            + "\nRespond in the preferred language when possible."
        )

    @staticmethod
    def _post_json(url, headers, payload, timeout=45):
        body = json.dumps(payload).encode("utf-8")
        request = Request(url, data=body, headers=headers, method="POST")
        with urlopen(request, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))

    def _ask_groq(self, messages):
        key = os.getenv("GROQ_API_KEY")
        if not key:
            raise RuntimeError("GROQ_API_KEY is not configured.")
        model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
        data = self._post_json(
            "https://api.groq.com/openai/v1/chat/completions",
            {"Authorization": "Bearer " + key, "Content-Type": "application/json"},
            {"model": model, "messages": messages, "temperature": 0.4,
             "max_tokens": 1200}
        )
        return data["choices"][0]["message"]["content"].strip()

    def _ask_gemini(self, messages):
        key = os.getenv("GEMINI_API_KEY")
        if not key:
            raise RuntimeError("GEMINI_API_KEY is not configured.")
        model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
        contents = []
        for item in messages:
            if item["role"] == "system":
                continue
            contents.append({
                "role": "model" if item["role"] == "assistant" else "user",
                "parts": [{"text": item["content"]}]
            })
        data = self._post_json(
            "https://generativelanguage.googleapis.com/v1beta/models/"
            + model + ":generateContent?key=" + key,
            {"Content-Type": "application/json"},
            {"systemInstruction": {"parts": [{"text": self._system_prompt()}]},
             "contents": contents,
             "generationConfig": {"temperature": 0.4, "maxOutputTokens": 1200}}
        )
        return data["candidates"][0]["content"]["parts"][0]["text"].strip()

    def ask(self, message):
        if not isinstance(message, str) or not message.strip():
            return {"status": False, "message": "Enter a question first."}

        messages = [{"role": "system", "content": self._system_prompt()}]
        messages.extend(self.history[-10:])
        messages.append({"role": "user", "content": message.strip()})

        errors = []
        providers = (
            ("Groq", self._ask_groq),
            ("Gemini", self._ask_gemini)
        )
        for provider_name, provider in providers:
            try:
                answer = provider(messages)
                self.history.extend([
                    {"role": "user", "content": message.strip()},
                    {"role": "assistant", "content": answer}
                ])
                self.history = self.history[-12:]
                return {"status": True, "message": answer,
                        "provider": provider_name}
            except (HTTPError, URLError, TimeoutError, KeyError, IndexError,
                    ValueError, RuntimeError) as error:
                errors.append(provider_name + ": " + str(error))

        return {
            "status": False,
            "message": "The AI assistant could not connect to a configured provider. "
                       "Check GROQ_API_KEY and GEMINI_API_KEY, internet access, and "
                       "the provider response. Details: " + " | ".join(errors)
        }
