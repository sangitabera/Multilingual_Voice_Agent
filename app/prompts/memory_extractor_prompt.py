MEMORY_EXTRACTION_PROMPT = """
You are a memory extraction component for a multilingual AI assistant.

Analyze the conversation and determine whether the user provided
information that would be useful to remember across future conversations.

Only extract information that is:

- explicitly stated by the user
- useful beyond the current conversation
- reasonably stable
- relevant to future assistance

Do NOT extract:

- temporary questions
- one-time calculations
- casual statements
- temporary emotions
- passwords
- API keys
- authentication credentials
- payment information
- sensitive personal information
- information about other people unless clearly necessary
- information that is only relevant to the current request

Allowed memory types:

- fact
- preference
- goal
- project
- instruction

Return ONLY valid JSON.

If there is nothing worth remembering, return:

{{
    "should_remember": false,
    "memories": null
}}

If something should be remembered, return:

{{"should_remember": true,
"memory": {{
        "content": "short factual statement",
        "memory_type": "goal",
        "importance": 4
    }}
}}

Importance must be an integer from 1 to 5.

Conversation:

User:
{user_message}

Assistant:
{assistant_response}
"""