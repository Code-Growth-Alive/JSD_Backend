# JSD Grands Lacs — Website & Back-office

Django website and administration back-office for **JSD Grands Lacs**, a non-profit organisation ([jsdgrandslacs.org](https://jsdgrandslacs.org)). The public site presents articles, projects, job offers and calls for tenders, team and testimonials, and accepts donations; the back-office lets staff manage all of that content.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.1-092E20?logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Summernote](https://img.shields.io/badge/Editor-Summernote-4d4d4d)
![WhiteNoise](https://img.shields.io/badge/Static-WhiteNoise-blue)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

## Features

**Public site**
- Articles by category, search, likes and comments, social sharing.
- Projects with images, job offers and calls for tenders with online applications.
- Team, testimonials (visitors can submit one), about and contact pages.
- Donation form and maintenance page.

**Back-office (`/admin/`)**
- Blog: create, edit, archive, finish or draft articles (Summernote rich-text editor); comment moderation.
- Projects, project reports and funders (*bailleurs*).
- Recruitment: job offers, applications (accept / refuse / waiting), volunteers.
- Donations (validate / unvalidate), testimonials moderation, newsletter.
- User management and password change.

## Architecture

| App | Models | Responsibility |
|---|---|---|
| `main/` | — | Settings, root URLs, home view |
| `client/` | — | Public website views |
| `dashboard/` | `Article`, `ArticleImage`, `Comment`, `Partenaire`, `Projet`, `ProjetImage`, `Campaign`, `Donation` | Back-office and content models |
| `recrutement/` | `JobOffer`, `JobSubmission` | Job offers and applications |
| `user/` | `User`, `Testimony`, `Equipe` | Custom user, testimonials, team |
| `donation/` | — | Donation views |
| `static/`, `*/templates/` | — | Front-end theme and templates |

## Main routes

| Route | Description |
|---|---|
| `/` | Home |
| `/articles/`, `/article/<id>/`, `/articles/category/<category>/`, `/search` | Blog |
| `/projets/`, `/projet/<id>` | Projects |
| `/offres/`, `/appel_offres/`, `/offre/<id>`, `/submit/<id>/` | Job offers, tenders, applications |
| `/team/`, `/testimonies/`, `/about/`, `/contact/` | Information pages |
| `/donation/create/` | Donation |
| `/user/login/`, `/user/logout/`, `/user/forget_password/` | Authentication |
| `/admin/…` | Back-office (articles, projects, job offers, volunteers, donations, users, testimonies, funders, newsletter) |
| `/recrutement/…` | Recruitment views |
| `/admin_django/` | Django admin |

## Getting started

```bash
git clone https://github.com/Code-Growth-Alive/JSD_Backend.git
cd JSD_Backend
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
export DJANGO_SECRET_KEY="change-me"    # see .env.example
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

| Variable | Default | Purpose |
|---|---|---|
| `DJANGO_SECRET_KEY` | `secret_key.txt` if present, else an insecure dev key | Secret key |
| `DJANGO_DEBUG` | `True` | Set to `False` in production |
| `EMAIL_HOST_PASSWORD` | — | SMTP password for `newsletter@jsdgrandslacs.org` |
| `DB_PASSWORD` | — | Password for the optional MySQL configuration (commented out in `settings.py`) |

## Deployment

Deployed with Passenger (`passenger_wsgi.py`). Static files are served by WhiteNoise (`python manage.py collectstatic`).

## License

[MIT](LICENSE) © Code Growth Alive
