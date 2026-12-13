# Campus Management System

A web-based Campus Management System developed with Django to organize and manage university students, departments, and courses.

## Overview

Campus Management System is a Django-based web application designed to simplify academic administration. It provides a centralized platform for managing student information, organizing academic departments, and maintaining course records.

The project follows Django's Model-View-Template (MVT) architecture and demonstrates core backend development concepts, including database relationships, URL routing, template inheritance, and Django Admin customization.

## Technologies Used

- **Python** – Backend programming language
- **Django** – Web framework
- **SQLite** – Relational database
- **HTML5** – Page structure
- **CSS3** – Custom styling
- **Bootstrap 5.3** – Responsive user interface
- **Bootstrap Icons** – Interface icons

## Key Features

### Student Management
- Store student information, including names, email addresses, and student numbers.
- Manage student registration status.
- Organize student records in the database.
- Search and browse student records.

### Department Management
- Create and manage academic departments.
- Generate URL-friendly slugs automatically.
- Maintain department descriptions.
- Organize departments alphabetically.

### Course Management
- Create and manage university courses.
- Assign courses to academic departments.
- Associate multiple students with courses.
- Track course activation status.

### Dashboard
- Display academic management information.
- Show student and course statistics.

### Django Admin Customization
- Customized administration interface.
- Organized model listings.
- Search and filtering options.
- Custom administrative actions.

## Project Architecture

The application follows Django's MVT architecture.

```text
backend1/
│
├── backend1/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── campusmanagementsystem/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── tests.py
│
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── students.html
│   └── student_detail.html
│
├── static/
│   └── css/
│       └── style.css
│
├── media/
├── db.sqlite3
└── manage.py
```

## Database Models

The application currently contains three main models:

| Model | Description |
|---|---|
| Student | Stores student information and academic status. |
| Department | Represents academic departments. |
| Course | Stores course information and department associations. |

### Database Relationships

- **Department → Course:** One-to-Many relationship using `ForeignKey`.
- **Student ↔ Course:** Many-to-Many relationship using `ManyToManyField`.

These relationships are implemented using Django ORM.

## How to Run Locally

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd backend1
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Django

```bash
python -m pip install django
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Create an Administrator Account

```bash
python manage.py createsuperuser
```

### 8. Start the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

- Home: http://127.0.0.1:8000/
- Students: http://127.0.0.1:8000/campus/students/
- Admin Panel: http://127.0.0.1:8000/admin/

## Learning Objectives

This project demonstrates practical experience with:

- Django MVT architecture
- Django models and ORM
- One-to-Many and Many-to-Many relationships
- URL routing and namespacing
- Function-based views
- Django template inheritance
- Static files and Bootstrap integration
- Django Admin customization
- Database migrations

## Future Improvements

Potential improvements include:

- Teacher management
- Student enrollment management
- Course performance tracking
- Advanced filtering and reporting
- User authentication and role-based permissions

## Author

**Zaur Masmaliyev**

Data Analytics Student

## License

This project was developed for educational purposes.