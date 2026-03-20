import requests
import os
from dotenv import load_dotenv

load_dotenv()

class MistralClient:
    def __init__(self, model="mistralai/mistral-large-3-675b-instruct-2512"):
        """
        Initializes the Mistral client with the NVIDIA API.
        """
        self.api_key = os.getenv("NVIDIA_API_KEY")
        self.invoke_url = "https://integrate.api.nvidia.com/v1/chat/completions"
        self.model = model

        if not self.api_key:
            print("Warning: NVIDIA_API_KEY not found in .env file.")

    def chat_completion(self, prompt, system_prompt=None, max_tokens=2048, temperature=0.15):
        """
        Sends a request to the Mistral model via NVIDIA API.
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Accept": "application/json"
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

        try:
            response = requests.post(self.invoke_url, headers=headers, json=payload)
            response.raise_for_status()
            return response.json()['choices'][0]['message']['content']
        except Exception as e:
            return f"Error communicating with AI: {e}"

if __name__ == "__main__":
    client = MistralClient()
    print(client.chat_completion("Hello! This is a test of your personal memory intelligence."))
