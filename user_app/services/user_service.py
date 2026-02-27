from user_app.model.user_model import users
from user_app.model.educational_qualifications import qualification
from user_app.model.working_experience import work_experience
from user_app.model.achievements import achievements
from user_app.model.skills import skills
from user_app.model.recomendation import recomendation
from utils.db_utils import db

class User_info_service:
    @staticmethod
    def add_user_info(first_name, last_name, phone_number, email_id, social_media_profile, address, age):
        user = users(first_name=first_name, last_name=last_name, phone_number=phone_number, 
                     email_id=email_id, social_media_profile=social_media_profile, address=address, age=age)
        db.session.add(user)
        db.session.commit()
        return user.id

    @staticmethod
    def add_educational_qualification(user_id, degree, institution, year):
        edu = qualification(user_id=user_id, degree=degree, institution=institution, year=year)
        db.session.add(edu)
        db.session.commit()

    @staticmethod
    def add_working_experience(user_id, company_name, post, joining_date, ending_date, years_of_experience):
        work = work_experience(user_id=user_id, company_name=company_name, post=post, 
                               joining_date=joining_date, ending_date=ending_date, years_of_experience=years_of_experience)
        db.session.add(work)
        db.session.commit()

    @staticmethod
    def add_skills(user_id, skill, projects, proficiency_level, languages_known):
        sk = skills(user_id=user_id, skill=skill, projects=projects, 
                    proficiency_level=proficiency_level, languages_known=languages_known)
        db.session.add(sk)
        db.session.commit()

    @staticmethod
    def get_full_user_data(email_id):
        # Helper method to gather all data for the LLM
        user = users.query.filter_by(email_id=email_id).first()
        if not user:
            return None
        
        # In a real app, you'd perform joins or multiple queries here
        return {
            "first_name": user.first_name,
            "last_name": user.last_name,
            "phone_number": user.phone_number,
            "email_id": user.email_id,
            "work_experience": "Extracted from DB", # Simplified for brevity
            "education": "Extracted from DB",
            "skills": "Extracted from DB"
        }