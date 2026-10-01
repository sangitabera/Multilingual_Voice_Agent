class VoiceAIException(Exception):
    """Base exception for the Voice AI application."""

    def __init__(self, message: str, status_code: int = 500,):
        self.message = message
        self.status_code = status_code

        super().__init__(message)


class AudioProcessingError(VoiceAIException):
    """Raised when audio processing fails."""

    def __init__(self, message: str):
        super().__init__(
            message=message,
            status_code=400,
        )


class AgentProcessingError(VoiceAIException):
    """Raised when agent processing fails."""

    def __init__(self, message: str):
        super().__init__(
            message=message,
            status_code=500,
        )