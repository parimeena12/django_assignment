# Django Multi-Page Website

## Project Overview

This project is a basic multi-page web application developed using Django. It contains five different pages, each connected to a separate Django view function through URL routing.

## Pages

1. **Home** – Welcomes visitors to the website.
2. **About Us** – Provides information about the website and its mission.
3. **Content** – Displays informative content about different topics.
4. **Contact Us** – Contains a contact form with the following fields:
   - Name
   - Email
   - Subject
   - Query
   - Mobile
5. **FAQ** – Displays frequently asked questions and their answers.

## Technologies Used

- Python
- Django
- HTML5
- Git and GitHub

## Project Structure

```text
myapp/
├── migrations/
├── templates/
│   └── myapp/
│       ├── home.html
│       ├── aboutus.html
│       ├── content.html
│       ├── contactus.html
│       └── faq.html
├── __init__.py
├── admin.py
├── apps.py
├── models.py
├── tests.py
├── urls.py
└── views.py
```

## Setup Instructions

1. Create or open a Django project.
2. Install Django using:

   `pip install django`

3. Add `myapp` to `INSTALLED_APPS` in the project's `settings.py`.
4. Include the app's URL configuration in the main project's `urls.py`.
5. Run the development server:

   `python manage.py runserver`

6. Open `http://127.0.0.1:8000/` in your browser.

## Features

- Five separate Django view functions.
- Five different HTML templates.
- URL routing using Django's `path()` and `include()`.
- Contact form with five required fields.
- FAQ section.

## Author

Developed as part of a Django application assignment.
