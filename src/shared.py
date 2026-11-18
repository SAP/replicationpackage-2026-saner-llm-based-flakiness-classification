from langchain_openai import ChatOpenAI
from typing import List, Dict
from dotenv import load_dotenv

load_dotenv()


def setup_models() -> List[Dict]:
    kwargs = dict({"temperature": 0, "max_tokens": None, "seed": 42})
    # chattie_g = ChatOpenAI(proxy_model_name="gpt-4o", **kwargs)
    chattie_g_oss = ChatOpenAI(
        model="openai/gpt-oss-120b",
        api_key="not-needed",
        base_url="http://localhost:8000/v1",  # your vLLM endpoint
        **kwargs,
    )

    return [
        {"name": "mistralai--mistral-large-instruct", "model": chattie_g_oss},
        # {"name": "gpt-4o", "model": chattie_g},
    ]


class ResponseException(Exception):
    pass


# @backoff.on_exception(backoff.expo, ResponseException, max_time=120)
def get_response(chain, prompt):
    try:
        return chain.invoke({"text": prompt})
    except Exception as e:
        raise ResponseException(e)
