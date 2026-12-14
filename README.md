# Learning Log

Learning Log is a Django web application for recording what you learn. Users can create an account, organize their notes into topics, and add, edit, or delete entries for those topics. Entries and topics belong to the account that created them.

<img width="1511" height="515" alt="New_topic" src="https://github.com/user-attachments/assets/0d294c38-57ee-4a5c-9847-aaa6099185f3" />
<img width="1512" height="511" alt="Topic" src="https://github.com/user-attachments/assets/7a298a6d-ca6d-4f8f-80b7-d386bc07d2b0" />
<img width="1512" height="593" alt="Edit_entry" src="https://github.com/user-attachments/assets/21bef79b-b657-42c8-9b0e-9851d95ee20f" />





## Features

- User registration, login, and logout
- Private topic and entry lists for each user
- Create, view, edit, and delete entries
- Create and delete topics
- Bootstrap 5 interface
- Django admin interface
- Ownership checks that prevent users from modifying other users' data
- SQLite database for local development
- Upsun deployment configuration with PostgreSQL

## Tech Stack

- Python 3.12
- Django 6.1
- django-bootstrap5
- SQLite
- PostgreSQL for deployment
- Gunicorn for the production web process

## Project Structure

```text
learning_logs/       Topic and entry models, views, forms, URLs, templates, and tests
accounts/            Registration and authentication views and templates
ll_project/          Django project settings and top-level URL configuration
templates/           Project-level 404 and 500 error templates
.upsun/config.yaml   Upsun application, database, and deployment configuration
db.sqlite3           Local development database
manage.py            Django management entry point
```

## Getting Started

### Prerequisites

- Python 3.12 or a compatible Python 3 release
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

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Start the development server

```bash
python manage.py runserver
```

Open <http://127.0.0.1:8000/> in a browser.

## Usage

1. Register a new account or log in.
2. Open **Topics** and create a topic.
3. Open the topic and add entries describing what you learned.
4. Use the topic or entry controls to edit or delete content.

## Testing

Run the Django test suite:

```bash
python manage.py test
```

The suite currently covers models, forms, authentication requirements, topic and entry CRUD operations, and ownership restrictions.

## Django Admin

Create an administrator account:

```bash
python manage.py createsuperuser
```

Then open <http://127.0.0.1:8000/admin/>.

## Deployment

The repository includes an Upsun configuration in `.upsun/config.yaml`. It defines:

- Python 3.12 application runtime
- Gunicorn as the web server
- PostgreSQL 17
- Static file storage
- Automatic migrations and `collectstatic` during deployment

The deployed settings switch to PostgreSQL and disable Django debug mode when Upsun configuration is detected. Remote-only dependencies are listed in `requirements_remote.txt`.
