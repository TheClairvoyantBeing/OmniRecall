import os
import time
try:
    import requests
except ImportError:
    requests = None

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

class MistralClient:
    def __init__(self, model="mistralai/mistral-large-3-675b-instruct-2512"):
        """
        Initializes the Mistral client with the NVIDIA API.
        """
        self.api_key = os.getenv("NVIDIA_API_KEY", "")
        self.invoke_url = "https://integrate.api.nvidia.com/v1/chat/completions"
        self.model = model

    def chat_completion(self, prompt: str, system_prompt: str = None, max_tokens: int = 2048, temperature: float = 0.15, max_retries: int = 3) -> str:
        """
        Sends a request to the Mistral model via NVIDIA API with exponential backoff retry logic.
        """
        if not self.api_key:
            return f"[OmniRecall Offline Mode] NVIDIA_API_KEY is not configured in environment. Query received: '{prompt[:100]}...'"

        if requests is None:
            return "[OmniRecall Error] 'requests' package is not installed."

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Accept": "application/json",
            "Content-Type": "application/json"
        }

        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "top_p": 1.00,
            "stream": False
        }

        last_err = None
        for attempt in range(1, max_retries + 1):
            try:
                response = requests.post(self.invoke_url, headers=headers, json=payload, timeout=30)
                if response.status_code == 200:
                    data = response.json()
                    return data['choices'][0]['message']['content']
                elif response.status_code in (429, 500, 502, 503, 504):
                    wait = attempt * 2
                    time.sleep(wait)
                    last_err = f"HTTP {response.status_code}: {response.text}"
                else:
                    return f"API Error ({response.status_code}): {response.text}"
            except Exception as e:
                last_err = str(e)
                time.sleep(attempt)

        return f"Error communicating with AI after {max_retries} retries: {last_err}"


if __name__ == "__main__":
    client = MistralClient()
    print(client.chat_completion("Hello! This is a test of your personal memory intelligence."))
