import json
import re

from app.llm.client import LLMClient
from app.prompts.memory_extractor_prompt import MEMORY_EXTRACTION_PROMPT


class MemoryExtractor:

    def __init__(self, model: str = "openai/gpt-oss-120b"):
        self.model = model

    async def extract(
        self,
        user_message: str,
        assistant_response: str) -> dict:

        prompt = MEMORY_EXTRACTION_PROMPT.format(
            user_message=user_message,
            assistant_response=assistant_response
        )

        # Create the Ollama LLM inside the current event loop.
        llm = LLMClient(
            model=self.model
        ).get_model()

        response = await llm.ainvoke(prompt)

        content = response.content

        if isinstance(content, list):
            content = " ".join(
                str(item)
                for item in content
            )

        return self._parse_content(content)

    def _parse_content(self, content: str) -> dict:

        content = content.strip()

        content = re.sub(
            r"```json\s*",
            "",
            content,
            flags=re.IGNORECASE
        )

        content = re.sub(
            r"```\s*$",
            "",
            content
        )

        try:
            result = json.loads(content)

        except json.JSONDecodeError:
            return {
                "should_remember": False,
                "memory": None
            }

        return self._validate_result(result)

    def _validate_result(self, result: dict) -> dict:

        if not isinstance(result, dict):
            return {
                "should_remember": False,
                "memory": None,
            }

        should_remember = result.get(
            "should_remember",
            False
        )

        if not should_remember:
            return {
                "should_remember": False,
                "memory": None
            }

        memory = result.get("memory")

        if not isinstance(memory, dict):
            return {
                "should_remember": False,
                "memory": None,
            }

        content = memory.get("content")
        memory_type = memory.get("memory_type")
        importance = memory.get("importance", 3)

        allowed_types = {
            "fact",
            "preference",
            "goal",
            "project",
            "instruction",
        }

        if (
            not isinstance(content, str)
            or not content.strip()
        ):
            return {
                "should_remember": False,
                "memory": None
            }

        if memory_type not in allowed_types:
            return {
                "should_remember": False,
                "memory": None
            }

        try:
            importance = int(importance)

        except (TypeError, ValueError):
            importance = 3

        importance = max(
            1,
            min(importance, 5)
        )

        return {
            "should_remember": True,
            "memory": {
                "content": content.strip(),
                "memory_type": memory_type,
                "importance": importance,
            },
        }