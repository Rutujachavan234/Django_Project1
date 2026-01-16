# Django Student Registration Project

A simple **Django web application** for student registration, login, and dashboard with **MySQL database integration**. This project allows students to register, login, view their dashboard, and logout. Passwords are securely hashed.

---

## Features

- User registration with validation:
  - Full name, email, mobile, password, confirm password
  - Password confirmation
  - Email uniqueness check
- User login
- Dashboard displaying welcome message and user email
- Logout functionality
- MySQL database integration
- Attractive UI using HTML and embedded CSS

---

## Technologies Used

- Python 3.10
- Django 5.2.10
- MySQL 8.0
- HTML/CSS
- Git & GitHub

---

## Project Structure

student_project/
│
├── manage.py
├── student_project/
│ ├── init.py
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
│
├── students/
│ ├── migrations/
│ ├── templates/
│ │ ├── register.html
│ │ ├── login.html
│ │ └── dashboard.html
│ ├── init.py
│ ├── admin.py
│ ├── apps.py
│ ├── models.py
│ ├── urls.py
│ └── views.py
│
└── README.md


---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Rutujachavan234/Django_Project1.git
cd Django_Project1

2.Create a virtual environment and activate it:
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

3.Install dependencies:
pip install -r requirements.txt

4.Configure MySQL database in settings.py:
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'student_db',
        'USER': 'root',
        'PASSWORD': 'your_mysql_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}

5.Apply migrations:
python manage.py makemigrations
python manage.py migrate

6.Run the development server:
python manage.py runserver

7.Open your browser and go to:
http://127.0.0.1:8000/

Usage:
Visit the registration page to create a new account.
If already registered, use the login page.
After login, you will be redirected to the dashboard.
Click logout to end the session.
