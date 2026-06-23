# AI Prompt Portfolio Builder

A professional Flask-based portfolio builder that helps users create comprehensive portfolios showcasing their prompt engineering skills, projects, achievements, and experience.

## Features
- User registration and profile management
- Extended user profiles with education and social links
- Skills management with proficiency levels
- Project portfolio management
- Achievements tracking (certifications, internships, hackathons, awards)
- Prompt creation, versioning, and analysis
- Auto-generated professional portfolio page with hero section
- Portfolio scoring and analytics
- Evaluation reports with communication and completeness scores
- PDF report generation
- Dashboard and portfolio analytics

## Why This Project?
This portfolio builder demonstrates strong internship-worthy skills:
- Flask full-stack development
- Database design and relationships
- User authentication and authorization
- Form handling and validation
- Data analytics and scoring
- PDF generation
- UI/UX with Bootstrap
- Professional portfolio generation from user data

## Requirements
- Python 3.10+
- Flask
- Flask-Login
- Flask-WTF
- Flask-SQLAlchemy
- Flask-Migrate
- WTForms
- email-validator
- reportlab

## Installation
1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
2. Activate the environment:
   - Windows:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```
3. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

## Database setup
1. Initialize the migration repository (first time only):
   ```bash
   flask db init
   ```
2. Create a migration for the new schema:
   ```bash
   flask db migrate -m "Add portfolio features"
   ```
3. Apply migrations:
   ```bash
   flask db upgrade
   ```

## Run the app
Start the application with:
```bash
python run.py
```

Or on Windows, you can use the bundled batch file:
```powershell
.\run_app.bat
```

Then open `http://127.0.0.1:5000` in your browser.

## Project Workflow
```
1. User Registration/Login
2. Complete Profile (education, links)
3. Add Skills
4. Create Projects
5. Add Achievements
6. Create & Analyze Prompts
7. Auto-Generated Portfolio
8. View Analytics & Export PDF
```

## Database Schema
- **users**: Extended with phone, linkedin, github, college, degree, graduation_year
- **skills**: User skills with proficiency levels
- **projects**: Portfolio projects with descriptions and tech stack
- **achievements**: Certifications, internships, hackathons, awards
- **prompts**: User prompts with scoring
- **prompt_evaluations**: Analysis and scoring of prompts
- **activities**: User activity tracking

## Notes
- The app uses SQLite by default via `config.py`.
- Set `SECRET_KEY` and `DATABASE_URL` environment variables for production.
- Portfolio scores are calculated based on prompt quality, communication clarity, and profile completeness.
