import base64
import io
from PIL import Image
from groq import Groq
from backend.config import Config

class DiseaseDetector:
    @staticmethod
    def predict(image_bytes: bytes):
        client = Groq(api_key=Config.GROQ_API_KEY)
        try:
            # 1. Process Image
            img = Image.open(io.BytesIO(image_bytes))
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
            
            # Larger thumbnail for better detail detection
            img.thumbnail((1024, 1024)) 
            buffer = io.BytesIO()
            img.save(buffer, format="JPEG", quality=90)
            base64_image = base64.b64encode(buffer.getvalue()).decode('utf-8')

            # 2. Call Vision API with a more descriptive prompt
            chat_completion = client.chat.completions.create(
                model="llama-3.2-11b-vision-preview",
                messages=[{
                    "role": "user",
                    "content": [
                        {
                            "type": "text", 
                            "text": "Analyze this plant leaf image. First, identify the plant species. Second, identify any visible disease symptoms (spots, wilting, discoloration, fungi). If there is a disease, provide the common name. If it looks healthy, state 'Healthy [Plant Name]'. Be specific. Do not say you are unsure; provide the most likely diagnosis based on visual evidence."
                        },
                        {
                            "type": "image_url", 
                            "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}
                        }
                    ]
                }],
                temperature=0.1 # Very low for factual consistency
            )
            
            response_text = chat_completion.choices[0].message.content.strip()
            
            # Print to console for debugging so you can see what the AI actually says
            print(f"DEBUG: AI Vision Response: {response_text}")

            # If the response is too long (AI started explaining), we'll keep it as the name
            # but the Recommendation Engine will handle the details.
            return response_text, 0.95

        except Exception as e:
            print(f"DETECTOR ERROR: {e}")
            return "Detection Error", 0.0