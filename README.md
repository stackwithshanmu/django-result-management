# Student Result Management System (Django)

A web application for managing Higher Secondary (+2) student records and subject-wise marks.
Admins log in to add students and their marks. Students look up their own result with
their register number and date of birth.

## Features

- **Admin login** with session-based custom authentication; passwords are stored as salted PBKDF2 hashes, never plain text
- **Add students** with marks for Tamil, English, Maths, Physics, Chemistry and Biology
- **Automatic results:** total, percentage and Pass/Fail (pass mark 35 in every subject)
- **Duplicate check** on register numbers
- **View all students** in a table
- **Student result lookup** by register number + date of birth

## Tech stack

Python · Django · SQLite · HTML5 · CSS3 · JavaScript

## Run it locally

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create the database
python manage.py migrate

# 4. Create an admin login (choose your own username and password; it is hashed automatically)
python manage.py shell -c "from results.models import AdminUser; AdminUser.objects.create(username='admin', password='choose-a-password')"

# 5. Start the server
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Run the tests

```bash
python manage.py test results
```

11 automated tests cover login, password hashing, result calculation (total, percentage, pass/fail) and the student result lookup.

## Pages

| URL | Page |
|---|---|
| `/` | Admin login |
| `/dashboard/` | Admin dashboard |
| `/students/add/` | Add student and marks |
| `/students/all/` | All students table |
| `/result/` | Student result search |

## Configuration

For production, set these environment variables:

| Variable | Purpose |
|---|---|
| `DJANGO_SECRET_KEY` | Secret key (required in production) |
| `DJANGO_DEBUG` | `False` in production |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated host names |

## Author

**Shanmuga Priya S** · [GitHub](https://github.com/stackwithshanmu) · [LinkedIn](https://www.linkedin.com/in/shanmuga-priya-s2609)
