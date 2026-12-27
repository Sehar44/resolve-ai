

from app.config import get_settings
from langchain_google_genai import ChatGoogleGenerativeAI


def get_llm(
        temperature: float |None= None,
        model_name: str | None = None
) -> ChatGoogleGenerativeAI:
    settings = get_settings()

    return ChatGoogleGenerativeAI(
        model = (model_name if model_name is not None
                      else settings.llm_model),
        temperature = ( temperature if temperature is not None
                       else settings.llm_temperature),
        google_api_key = (settings.google_api_key.get_secret_value()),
        max_retries = settings.llm_max_retries,
        timeout = settings.llm_timeout
    )