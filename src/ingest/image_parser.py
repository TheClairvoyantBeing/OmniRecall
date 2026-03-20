import base64
import os
import requests
from src.llm.mistral_client import MistralClient

def encode_image(image_path):
    """
    Encodes an image to base64 string.
    """
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

class ImageParser:
    def __init__(self, llm_client=None):
        self.llm = llm_client or MistralClient()

    def describe_image(self, image_path):
        """
        Uses Mistral Vision to generate a detailed description of the image.
        """
        if not os.path.exists(image_path):
            return f"Error: Image {image_path} not found."

        base64_image = encode_image(image_path)
        
        # Mistral multimodal payload structure
        prompt = "Analyze this image in detail. Describe what is happening, any text visible, and the overall context for a searchable digital memory."
        
        # We need to modify MistralClient to support images or add a specific method here
        # For now, let's implement the specific call here using the client's auth data
        headers = {
            "Authorization": f"Bearer {self.llm.api_key}",
            "Accept": "application/json"
        }

        # Multimodal message format for Mistral (NVIDIA API version)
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
            response = requests.post(self.llm.invoke_url, headers=headers, json=payload)
            response.raise_for_status()
            return response.json()['choices'][0]['message']['content']
        except Exception as e:
            return f"Error analyzing image {image_path}: {e}"

if __name__ == "__main__":
    # Test
    # parser = ImageParser()
    # print(parser.describe_image("test_image.jpg"))
    pass
