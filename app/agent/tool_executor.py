import logging

logger = logging.getLogger('voice_agent')

async def execute_tool(tool, arguments):
    logger.info(
        "Executing tool = %s" \
        "arguments=%s",
        tool.name,
        arguments
    )
    try:
        result = await tool.ainvoke(arguments)
        logger.info(
            "Tool completed: %s",
            tool.name
        )
        return result
    except Exception as e:
        logger.exception(
            "Tool failed: %s",
            tool.name
        )
        return {
            'success': False,
            'error': str(e)
        }