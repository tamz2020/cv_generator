import google.generativeai as genai
import os
from dotenv import load_dotenv  # Added to load environment variables

# Load variables from .env file
load_dotenv()

# Configure your API Key from the environment variable
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

class LLMService:
    @staticmethod
    def generate_resume(user_data, job_title, extra_skills=None):
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Constructing the prompt
        prompt = f"""
        Act as a professional resume writer. Create a high-impact resume for the position of '{job_title}'.
        
        User Data:
        - Name: {user_data['first_name']} {user_data['last_name']}
        - Contact: {user_data['phone_number']}, {user_data['email_id']}
        - Experience: {user_data.get('work_experience', 'N/A')}
        - Education: {user_data.get('education', 'N/A')}
        - Skills: {user_data.get('skills', 'N/A')}
        - Added Skills for this Job: {extra_skills if extra_skills else 'None'}
        
        Instructions:
        1. Use a professional, modern template structure.
        2. Tailor the content specifically for a {job_title} role.
        3. Highlight achievements using the STAR method.
        4. Return the result in a clean Markdown format.
        """
        
        response = model.generate_content(prompt)
        return response.text