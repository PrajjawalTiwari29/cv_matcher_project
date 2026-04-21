import httpx
from tenacity import retry, wait_exponential, stop_after_attempt, retry_if_exception_type
from core.config import settings
from core.logger import logger

class LLMServiceException(Exception):
    pass

class LLMClient:
    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        # We use an async client to avoid blocking the FastAPI event loop during long LLM inferences.
        self.client = httpx.AsyncClient(timeout=settings.LLM_TIMEOUT_SECONDS)

    # Use Tenacity to retry transient errors / network errors / timeouts automatically
    @retry(
        wait=wait_exponential(multiplier=1, min=2, max=10),
        stop=stop_after_attempt(3),
        retry=retry_if_exception_type((httpx.RequestError, httpx.TimeoutException)),
        reraise=True
    )
    async def generate_completion(self, prompt: str) -> str:
        url = f"{self.base_url}/api/generate"
        payload = {
            "model": settings.LLM_MODEL,
            "prompt": prompt,
            "stream": False,
            "format": "json" # Ollama feature: forces the LLM to output valid JSON
        }
        
        logger.info("calling_llm", model=settings.LLM_MODEL, url=url)
        
        try:
            response = await self.client.post(url, json=payload)
            response.raise_for_status()
            
            data = response.json()
            return data["response"]
            
        except httpx.HTTPStatusError as e:
            logger.error("llm_http_error", status_code=e.response.status_code, response=e.response.text)
            raise LLMServiceException(f"LLM API returned {e.response.status_code}")
        except Exception as e:
            logger.exception("llm_request_failed", error=str(e))
            raise

# Singleton instance
llm_client = LLMClient()
