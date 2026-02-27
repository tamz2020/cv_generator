from flask import request, jsonify
from user_app.services.user_service import User_info_service
from user_app.services.llm_service import LLMService
from views.views import Views

class User_info:
    @staticmethod
    def save_and_generate_resume():
        data = request.get_json()
        email_id = data.get('email_id')
        job_title = data.get('job_title')
        
        # CHECK IF USER EXISTS
        user_data = User_info_service.get_full_user_data(email_id)
        
        if not user_data:
            # FIRST TIME USER: Save everything
            user_id = User_info_service.add_user_info(
                data.get('first_name'), data.get('last_name'), data.get('phone_number'),
                email_id, data.get('social_media_profile'), data.get('address'), data.get('age')
            )
            
            if user_id:
                User_info_service.add_educational_qualification(user_id, data.get('degree'), data.get('institution'), data.get('year'))
                User_info_service.add_working_experience(user_id, data.get('company_name'), data.get('post'), data.get('joining_date'), data.get('ending_date'), data.get('years_of_experience'))
                User_info_service.add_skills(user_id, data.get('skill'), data.get('projects'), data.get('proficiency_level'), data.get('languages_known'))
                
            # Re-fetch the saved data for the LLM
            user_data = User_info_service.get_full_user_data(email_id)
        
        # RETURNING USER or RECENTLY SAVED: Generate Resume
        extra_skills = data.get('new_job_skills') # Only used if user is applying for a new job later
        resume_content = LLMService.generate_resume(user_data, job_title, extra_skills)
        
        return jsonify({
            "message": "Resume generated successfully",
            "resume": resume_content
        })