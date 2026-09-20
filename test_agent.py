from app.agent.graph import workflow

result = workflow.invoke(
    {'user_message': "What is Artifical Intelligence ?", 'output_language': "English"}
)
print(result['response'])