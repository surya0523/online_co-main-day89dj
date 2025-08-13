Project Setup
Dependencies-ஐ நிறுவுதல்:
முதலில், Django மற்றும் Django Rest Framework-ஐ நிறுவ வேண்டும்.

pip install Django djangorestframework

Database Migrations:
models-ஐ database-இல் உருவாக்க, makemigrations மற்றும் migrate-ஐ இயக்கவும். tracker என்ற புதிய app பெயரைக் கவனத்தில் கொள்ளவும்.

python manage.py makemigrations tracker
python manage.py migrate

Superuser-ஐ உருவாக்குதல்:
Admin panel-ஐ அணுக ஒரு superuser கணக்கை உருவாக்கவும்.

python manage.py createsuperuser

Development Server-ஐ தொடங்குதல்:
project-ஐ இயக்க, development server-ஐ தொடங்கவும்.

python manage.py runserver

API-களைப் பயன்படுத்துதல்:

Instructor-ஐ உருவாக்குதல் (POST): http://127.0.0.1:8000/api/instructors/ என்ற URL-க்கு JSON body-வுடன் ஒரு POST request அனுப்பவும்.

Course-ஐ உருவாக்குதல் (POST): http://127.0.0.1:8000/api/courses/ என்ற URL-க்கு JSON body-வுடன் ஒரு POST request அனுப்பவும்.

Course-களைப் பட்டியலிடுதல் (GET): http://127.0.0.1:8000/api/courses/ என்ற URL-ஐ அணுகவும்.

Query Param-ஐப் பயன்படுத்தி Filter செய்தல்: http://127.0.0.1:8000/api/courses/?instructor_id=1 என்று URL-இல் instructor_id-ஐ சேர்த்து, ஒரு குறிப்பிட்ட பயிற்றுனரின் வகுப்புகளை மட்டும் பார்க்கலாம்.

ஒரு Course-ஐப் பெறுதல், மாற்றுதல், நீக்குதல்: http://127.0.0.1:8000/api/courses/1/ என்ற URL-ஐப் பயன்படுத்தி ஒரு குறிப்பிட்ட course-ஐ அணுகலாம்.