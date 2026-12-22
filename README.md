# Job 01: Clinic Doctor Directory Website

Run the following commands in the terminal:

```bash
git clone https://github.com/Robiul-Coder007/Job-01-Clinic-Doctor-Directory-Website.git .
cd Job-01-Clinic-Doctor-Directory-Website
python -m venv env
.\env\scripts\activate
pip install django
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py runserver