# GrownLearn

A Django-based Learning Management System (LMS) built to learn full-stack web development and manage courses, students, lecturers, quizzes, and grades in one place.

> This is an open learning/beginner-friendly project—feedback, ideas, and contributions are always welcome!

## Features

- **Role-based accounts:** Separate views for Admins, Lecturers, and Students.
- **Course & Program management:** Create programs, allocate courses, and let students register or drop courses.
- **Scores & Grades:** Lecturers can enter attendance, mid-exam, final-exam, and assignment scores; totals, averages, and grades are calculated automatically.
- **Quizzes:** Multiple-choice and True/False quizzes with randomized question order, progress tracking, and quiz marking.
- **Course materials & PDFs:** Upload course files/videos and generate PDF registration slips and grade results.
- **News & Events:** Share announcements on the home feed and view basic school analytics on the admin dashboard.

## Requirements

- [Python 3.8+](https://www.python.org/downloads/)

## Local Setup

1. Clone the repository:

```bash
git clone https://github.com/akshatjaink/GrownLearn.git
cd GrownLearn
```

2. Create and activate a virtual environment, then install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root by copying `.env.example` and updating the values for your local setup.

4. Run migrations and create a superuser:

```bash
python manage.py migrate
python manage.py createsuperuser
```

5. Start the development server:

```bash
python manage.py runserver
```

Then open `http://127.0.0.1:8000` in your browser.
