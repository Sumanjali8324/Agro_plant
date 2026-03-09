from groq import Groq
from backend.config import Config

class RecommendationEngine:
    @staticmethod
    def get_treatment(disease_analysis: str):
        # Only block if it's a code-level error
        if "Detection Error" in disease_analysis:
            return "The system encountered an error reading the image. Please try again."

        client = Groq(api_key=Config.GROQ_API_KEY)
        
        # We pass the full analysis from the Vision model to the Treatment model
        prompt = f"""
        A plant analysis was performed. Analysis: "{disease_analysis}"
        
        Based on this analysis:
        1. Confirm the most likely Disease Name.
        2. Provide professional treatment steps (Organic & Chemical).
        3. Provide prevention tips.
        
        Format the response with clear headings and bullet points. 
        If the plant was identified as 'Healthy', provide tips on how to keep it that way.
        """

        try:
            completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.5
            )
            return completion.choices[0].message.content
        except Exception as e:
            print(f"GROQ RECOMMENDATION ERROR: {e}")
            return "Diagnosis complete, but treatment recommendations are currently unavailable."