import asyncio

from langchain_core.messages import HumanMessage, AIMessage
from app.agent.tools import load_mcp_tools
from app.agent.graph import build_workflow


class VoiceAgent:

    def __init__(self):
        self.tools = None
        self.graph = None
        self.workflow = None
        self.client = None
        self.conn = None

    async def process(
        self,
        user_message: str,
        output_language: str,
        thread_id: str,
        input_language: str | None = None,
        selected_locale: str | None = None,
        selected_voice: str | None = None,
    ):

        # Build workflow on the SAME event loop
        # that will execute ainvoke().
        workflow, client, conn = await build_workflow()

        config = {
            "configurable": {
                "thread_id": thread_id
            }
        }

        try:

            result = await workflow.ainvoke(
                {
                    "user_message": user_message,
                    "input_language": input_language,
                    "output_language": output_language,
                    "selected_locale": selected_locale,
                    "selected_voice": selected_voice,
                    "messages": [
                        HumanMessage(content=user_message)
                    ],
                },
                config=config,
            )

            messages = result.get("messages", [])

            response = self._extract_response(messages)

            return {
                "response": response,
                "messages": messages,
            }

        finally:
            await client.close()
            await conn.close()

    async def get_conversation_history(
        self,
        thread_id: str,
    ):

        # A new workflow/checkpointer must be created
        # on the current event loop.
        workflow, client, conn = await build_workflow()

        config = {
            "configurable": {
                "thread_id": thread_id
            }
        }

        try:

            state = await workflow.aget_state(config)

            if not state:
                return []

            values = state.values or {}

            messages = values.get("messages", [])

            return self._convert_messages_to_ui_format(messages)

        except Exception as e:

            print(
                f"Failed to load conversation history: {e}"
            )

            return []

        finally:
            await client.close()
            await conn.close()

    def _convert_messages_to_ui_format(self, messages):

        history = []

        current_user_message = None

        for message in messages:

            if isinstance(message, HumanMessage):

                current_user_message = self._content_to_string(
                    message.content
                )

            elif isinstance(message, AIMessage):

                assistant_message = self._content_to_string(
                    message.content
                )

                if not assistant_message.strip():
                    continue

                if current_user_message is not None:

                    history.append(
                        {
                            "user": current_user_message,
                            "assistant": assistant_message,
                        }
                    )

                    current_user_message = None

        return history

    def _extract_response(self, messages):

        if not messages:
            return ""

        for message in reversed(messages):

            if isinstance(message, AIMessage):

                content = self._content_to_string(
                    message.content
                )

                if content.strip():
                    return content

        return ""

    @staticmethod
    def _content_to_string(content):

        if isinstance(content, str):
            return content

        if isinstance(content, list):

            parts = []

            for item in content:

                if isinstance(item, str):
                    parts.append(item)

                elif isinstance(item, dict):

                    text = item.get("text")

                    if text:
                        parts.append(str(text))

            return " ".join(parts)

        if content is None:
            return ""

        return str(content)
