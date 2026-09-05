import base64
import os
try:
    import requests
except ImportError:
    requests = None

from src.llm.mistral_client import MistralClient

def encode_image(image_path: str) -> str:
    """
    Encodes an image to base64 string.
    """
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

class ImageParser:
    def __init__(self, llm_client=None):
        self.llm = llm_client or MistralClient()

    def describe_image(self, image_path: str) -> str:
        """
        Uses Mistral Vision to generate a detailed description of the image.
        """
        if not os.path.exists(image_path):
            return f"Error: Image {image_path} not found."

        base64_image = encode_image(image_path)
        
        prompt = "Analyze this image in detail. Describe what is happening, any text visible, and the overall context for a searchable digital memory."
        
        if not getattr(self.llm, 'api_key', None):
            return f"[Offline Image Ingestion] Image {os.path.basename(image_path)} encoded ({len(base64_image)} b64 bytes). NVIDIA_API_KEY required for multimodal vision synthesis."

        if requests is None:
            return "[OmniRecall Error] 'requests' package is not installed."

        headers = {
            "Authorization": f"Bearer {self.llm.api_key}",
            "Accept": "application/json"
        }

        messages = [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}
                    }
                ]
            }
        ]

        payload = {
            "model": self.llm.model,
            "messages": messages,
            "max_tokens": 1024,
            "temperature": 0.15,
            "stream": False
        }

        try:
            response = requests.post(self.llm.invoke_url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            return response.json()['choices'][0]['message']['content']
        except Exception as e:
            return f"Error calling Vision API: {e}"
