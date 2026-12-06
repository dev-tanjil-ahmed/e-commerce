# 🛒 Naraz.com – E-commerce Website
**Naraz.com** is a Django-based e-commerce website designed to provide users with a simple and convenient online shopping experience.
## 🚀 Project Overview
Naraz.com is developed using Python and Django. The project uses SQLite as its default database and includes user authentication with email OTP verification.
## ✨ Features
- User Registration
- User Login
- Email OTP Verification
- User Authentication
- SQLite Database Integration
- Static Files and Media Management
- Django Admin Panel
## 🛠️ Technologies Used
| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Django | Web Framework |
| SQLite | Database |
| HTML5 | Frontend Structure |
| CSS3 | Website Styling |
| JavaScript | Frontend Interaction |
| Git & GitHub | Version Control |
## 📁 Project Structure
```text
Naraz.com/
├── Auth/
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── Config/
│   ├── settings.py
│   └── urls.py
├── templates/
├── static/
│   └── css/
├── media/
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```
## ⚙️ Installation & Setup
### 1. Clone the Repository
```bash
git clone https://github.com/dev-tanjil-ahmed/e-commerce.git
```
### 2. Open Project Directory
```bash
cd e-commerce
```
### 3. Create Virtual Environment
```bash
python -m venv venv
```
### 4. Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```
### 5. Install Dependencies
```bash
pip install -r requirements.txt
```
### 6. Apply Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```
### 7. Create Superuser
```bash
python manage.py createsuperuser
```
### 8. Run Development Server
```bash
python manage.py runserver
```
Open your browser: http://127.0.0.1:8000/
## 📧 Email Configuration
Email OTP verification requires SMTP configuration. Configure these settings in Django `settings.py`:
- EMAIL_HOST
- EMAIL_PORT
- EMAIL_HOST_USER
- EMAIL_HOST_PASSWORD
- EMAIL_USE_TLS
- DEFAULT_FROM_EMAIL
**Important:** Keep email credentials and secret keys in environment variables. Never upload passwords or secret keys to GitHub.
## 🗄️ Database
This project uses Django's default SQLite database.
```text
db.sqlite3
```
## 🔐 Security Notes
- Do not upload your `.env` file.
- Do not upload your virtual environment (`venv/`).
- Do not expose email passwords or Django secret keys.
- Use Django's built-in password hashing and authentication features.
## 👨‍💻 Developer
**Project Name:** Naraz.com  
**Project Type:** E-commerce Website  
**Backend:** Python & Django  
**Database:** SQLite  
**Version Control:** Git & GitHub
## 📌 Project Status
🚧 Under Development
More e-commerce features and improvements will be added as development continues.
---
<<<<<<< HEAD
⭐ Thank you for visiting **Naraz.com**!
=======
⭐ Thank you for visiting **Naraz.com**!
>>>>>>> 95336783ced3bda00dba4d68bda46119858fdf81
