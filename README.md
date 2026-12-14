# Week 15 ConcenTra Lounge

A Django members-only lounge with a custom login, a protected dashboard, and a secure logout. Built for PC15 Python Programming 2 w/ Lab, Week 15: User Authentication & Security.

## Features

* Four pages: Sign in, Lounge dashboard, Signed out, and the Django admin
* Uses Django's built-in `User` model with `authenticate()`, `login()`, and `logout()`
* Dashboard protected with `@login_required`, so signed-out visitors are sent to the login page
* `LOGIN_URL` and `LOGIN_REDIRECT_URL` set in `settings.py`
* Logout works by POST only, with a CSRF token on every form
* `@never_cache` keeps the dashboard from being cached after logout
* Error message for a wrong username or password
* Sidebar with account, last login, and session status
* One shared `base.html` for the header and footer
* Emerald, cream, and gold design with a silk-style header and footer

## Built with

* Python
* Django 5.2
* HTML and CSS (Django templates)
* SQLite

## How to run

1. Clone or download this repository.
2. Install Django:

```
pip install django
```

3. Set up the database and create a test account:

```
python manage.py migrate
python manage.py createsuperuser
```

4. Start the server:

```
python manage.py runserver
```

5. Open http://127.0.0.1:8000/ in your browser.

## Project structure

```
concentra/
    static/
        css/style.css
        images/logo.png
    templates/
        base.html
        login.html
        dashboard.html
        logged_out.html
    urls.py
    views.py
lounge_project/
    settings.py
    urls.py
manage.py
```

## Author

Ashley Nicole Belamide, 3.8 BSIT
