# Learning Log

Learning Log is a Django web application for recording what you learn. Users create topics, add entries to those topics, and manage their own learning notes.

<img width="1511" height="515" alt="New topic" src="https://github.com/user-attachments/assets/0d294c38-57ee-4a5c-9847-aaa6099185f3" />
<img width="1512" height="511" alt="Topic" src="https://github.com/user-attachments/assets/7a298a6d-ca6d-4f8f-80b7-d386bc07d2b0" />
<img width="1512" height="593" alt="Edit entry" src="https://github.com/user-attachments/assets/21bef79b-b657-42c8-9b0e-9851d95ee20f" />

## Features

- User registration, login, and logout
- Private topic lists and topic detail pages
- Create and delete topics
- Create, edit, and delete entries
- Ownership checks that prevent cross-user access
- Bootstrap 5 and Bootstrap Icons interface
- Django admin interface
- SQLite or PostgreSQL database support through `django-environ`
- WhiteNoise static-file handling

## Tech Stack

- Python 3.12
- Django 6.1.3
- django-bootstrap5
- django-environ
- psycopg
- WhiteNoise
- Gunicorn

## Project Structure

```text
learning_logs/       Topic and entry models, views, forms, URLs, templates, and tests
accounts/            Registration and authentication views and templates
ll_project/          Django project settings and top-level URL configuration
templates/           Project-level 404 and 500 error templates
staticfiles/         Collected static files
manage.py            Django management entry point
requirements.txt     Python dependencies
```

## Getting Started

### Prerequisites

- Python 3.12
- `pip`

### 1. Clone the repository

```bash
git clone https://github.com/MykhailoMykhailiuk/Learning-Log.git
cd Learning-Log
```

### 2. Create and activate a virtual environment

macOS or Linux:

```bash
python3 -m venv ll_env
source ll_env/bin/activate
```

Windows:

```bash
python -m venv ll_env
ll_env\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```dotenv
SECRET_KEY=replace-with-a-long-random-secret
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DATABASE_URL=sqlite:///db.sqlite3
```

`DATABASE_URL` may point to a PostgreSQL database instead:

```dotenv
DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DATABASE
```

For production, set `DEBUG=False`, include the deployed hostname in `ALLOWED_HOSTS`, and configure HTTPS-related settings in the environment as needed:

```dotenv
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
SCRF_COOKIE_SECURE=True
SECURE_HSTS_SECONDS=31536000
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open <http://127.0.0.1:8000/>.

## Usage

1. Register a new account or log in.
2. Open **Topics** and create a topic.
3. Open the topic and add entries describing what you learned.
4. Edit or delete entries using the controls on the topic page.
5. Delete a topic with the trash button on the topic page.

## Testing

Run the Django test suite:

```bash
python manage.py test
```

The tests cover topic and entry models, forms, anonymous access restrictions, topic and entry CRUD operations, and ownership restrictions.

## Django Admin

Create an administrator account:

```bash
python manage.py createsuperuser
```

Then open <http://127.0.0.1:8000/admin/>.

## Static Files

Collect static files for a deployed environment:

```bash
python manage.py collectstatic
```
