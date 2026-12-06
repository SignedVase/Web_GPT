# Weekly Evaluations — Learning Project

[Português](README.md) | **English**

![Django 5.2](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)
![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![Status](https://img.shields.io/badge/status-work%20in%20progress-F59E0B)

An educational web application for **weekly evaluations**, built to learn full-stack development using Django, PostgreSQL, and fundamental web technologies.

The goal is to let authenticated participants rate configurable questions, enforce **one evaluation per user per week**, and eventually provide authorized administrators with question management and reporting tools.

> [!IMPORTANT]
> **This repository is an evolving learning project and prototype.** It is not production-ready. A future commercial implementation will be developed and maintained separately. No real client or participant data should be stored here.

## Features and progress

| Area | Status |
| --- | --- |
| HTML/CSS/JavaScript interface with interactive rating control | ✅ Interactive prototype |
| Django templates and static files | ✅ Implemented |
| `Pergunta`, `Avaliacao`, and `Resposta` models | ✅ Implemented |
| PostgreSQL persistence and relationships | ✅ Implemented |
| One evaluation per user and week | ✅ Database uniqueness constraint |
| One answer per question within an evaluation | ✅ Database uniqueness constraint |
| Django's built-in user authentication model | ✅ Available |
| Django Admin customization | 🚧 In progress |
| Application login and page-level authorization | 📋 Planned |
| Actual form submission and saving answers | 📋 Planned |
| History, averages, filtering, and dashboards | 📋 Planned |
| Complete score validation and production security | 📋 Planned |

**Important:** the form at `/avaliacao/` currently **simulates** submission. It does not save answers to PostgreSQL. Records have so far been created and queried for learning purposes through the ORM and database tools.

## Tech stack

- **Back end:** Python 3.12 and Django 5.2 LTS.
- **Database:** PostgreSQL through Django's ORM and Psycopg 3.
- **Front end:** plain HTML, CSS, and JavaScript.
- **Templates and static assets:** Django Templates and Django Staticfiles.
- **Authentication:** built-in `django.contrib.auth`.
- **Local configuration:** environment variables loaded with `python-dotenv`.

## Data model

```mermaid
erDiagram
    USER ||--o{ AVALIACAO : creates
    AVALIACAO ||--o{ RESPOSTA : contains
    PERGUNTA ||--o{ RESPOSTA : receives

    USER {
        int id PK
        string username
    }
    PERGUNTA {
        bigint id PK
        string enunciado
        boolean ativa
        int ordem
        int min
        int max
    }
    AVALIACAO {
        bigint id PK
        int usuario_id FK
        date inicio_semana
        datetime data
    }
    RESPOSTA {
        bigint id PK
        bigint avaliacao_id FK
        bigint pergunta_id FK
        int nota
    }
```

Two composite constraints protect data consistency:

- **`Avaliacao`:** unique `(usuario, inicio_semana)`.
- **`Resposta`:** unique `(avaliacao, pergunta)`.

Weeks are identified by their **Monday**. The project uses the `America/Sao_Paulo` time zone. Explicit validation for manually supplied week-start dates is still planned.

## Project structure

Simplified overview:

```text
.
├── config/                     # Django project settings and URLs
├── questionarios/
│   ├── migrations/             # Database migration history
│   ├── templates/questionarios/ # HTML templates
│   ├── static/questionarios/   # CSS and JavaScript
│   ├── models.py               # Pergunta, Avaliacao, and Resposta
│   ├── views.py                # Application views
│   └── admin.py                # Django Admin configuration
└── manage.py
```

## Running locally

### Requirements

- Python 3.12 (the version used during development).
- An installed and running PostgreSQL server.
- Git (optional, for cloning the repository).

Run the following commands from the directory containing `manage.py`.

### 1. Virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activation is typically `.venv\Scripts\Activate.ps1`.

### 2. Dependencies

If the repository includes an up-to-date `requirements.txt`, prefer:

```bash
pip install -r requirements.txt
```

Otherwise, install the project's main dependencies:

```bash
pip install "Django>=5.2,<5.3" "psycopg[binary]>=3,<4" python-dotenv
```

### 3. Database

Create a **local** PostgreSQL database and user. Example SQL (adjust to your environment):

```sql
CREATE USER weekly_eval_user WITH PASSWORD 'replace_with_a_strong_local_password';
CREATE DATABASE weekly_evaluations OWNER weekly_eval_user;
```

### 4. Environment variables

Create a `.env` file in the directory containing `manage.py`:

```dotenv
DJANGO_SECRET_KEY=replace_with_a_locally_generated_secret_key
DJANGO_DEBUG=True
DB_NAME=weekly_evaluations
DB_USER=weekly_eval_user
DB_PASSWORD=replace_with_a_strong_local_password
DB_HOST=localhost
DB_PORT=5432
```

Generate a random Django secret key after installing Django:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

**Never commit `.env`, passwords, secret keys, backups, or databases containing personal data.** Ensure `.env` and `.venv/` are ignored by Git. `DJANGO_DEBUG=True` is for local development only.

### 5. Migrate and run

```bash
python manage.py migrate
python manage.py check
python manage.py runserver
```

Open:

- **Evaluation prototype:** <http://127.0.0.1:8000/avaliacao/>
- **Django Admin:** <http://127.0.0.1:8000/admin/>

To create a local development superuser:

```bash
python manage.py createsuperuser
```

Administrative screens for the application models are still being customized.

## Roadmap

- [x] Django project setup and PostgreSQL connection.
- [x] Templates, CSS, and JavaScript interactions.
- [x] Models, foreign keys, and uniqueness constraints.
- [x] Exploratory create/read/update testing using the ORM.
- [ ] Django Admin customization and administrative permissions.
- [ ] Application login, logout, sessions, and authorization.
- [ ] Real evaluation form submissions and server-side validation.
- [ ] Per-user history and results.
- [ ] Averages, charts, and administrative filters.
- [ ] Automated tests, security review, and deployment preparation.

## Learning context

The project is developed incrementally, with an emphasis on understanding HTTP, HTML, CSS, JavaScript, Django, the ORM, PostgreSQL, authentication, and data integrity.

It documents a learning journey. Architecture, decisions, and features may evolve as development progresses; this repository does not represent a finished commercial product.

## Security and data

Use **fictional data only** in this public repository. Do not include credentials, real participant responses, client information, or production configuration. Do not deploy it publicly without a security and access-control review.

## License

A reuse license **has not been selected yet**. Check for an up-to-date `LICENSE` file before using or redistributing this code. Publishing source code on GitHub does not automatically grant a license to reuse it.
