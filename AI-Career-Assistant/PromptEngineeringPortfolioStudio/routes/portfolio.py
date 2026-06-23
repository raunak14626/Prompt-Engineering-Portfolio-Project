from flask import Blueprint, render_template, jsonify, request, flash
from flask_login import login_required, current_user
from models import Prompt, PromptEvaluation, Skill, Project, Achievement, db
from services.portfolio_generator import get_portfolio_data, DEFAULT_PORTFOLIO_PAYLOAD

portfolio_bp = Blueprint('portfolio', __name__, url_prefix='/portfolio')

@portfolio_bp.route('/view')
@login_required
def view_portfolio():
    data = get_portfolio_data(current_user)
    return render_template('portfolio_display.html', **data)

@portfolio_bp.route('/stats')
@login_required
def portfolio_stats():
    data = get_portfolio_data(current_user)
    return jsonify({
        'scores': data['scores'],
        'prompt_count': len(data['prompts']),
        'skill_count': len(data['skills']),
        'project_count': len(data['projects']),
        'achievement_count': len(data['achievements'])
    })

@portfolio_bp.route('/setup', methods=['POST'])
@login_required
def portfolio_setup():
    """Handle the default vs. create-own choice."""
    data = request.get_json() or {}
    choice = data.get('choice', 'default')

    if choice == 'default':
        # Populate user data from defaults
        defaults = DEFAULT_PORTFOLIO_PAYLOAD
        user_info = defaults['user']
        current_user.name = user_info.get('name', current_user.name)
        current_user.email = user_info.get('email', current_user.email)
        current_user.phone = user_info.get('phone', current_user.phone or '')
        current_user.linkedin = user_info.get('linkedin', current_user.linkedin or '')
        current_user.github = user_info.get('github', current_user.github or '')
        current_user.college = user_info.get('college', current_user.college or '')
        current_user.degree = user_info.get('degree', current_user.degree or '')
        current_user.graduation_year = user_info.get('graduation_year', current_user.graduation_year or 0)
        db.session.commit()

        # Add default skills
        if not current_user.skills:
            sample_skills = [
                ('Python', 'Advanced'),
                ('Flask', 'Advanced'),
                ('SQL', 'Intermediate'),
                ('Prompt Engineering', 'Advanced'),
                ('HTML', 'Intermediate'),
                ('CSS', 'Intermediate'),
                ('JavaScript', 'Intermediate'),
            ]
            for name, prof in sample_skills:
                db.session.add(Skill(user_id=current_user.id, skill_name=name, proficiency=prof))

        # Add default projects
        if not current_user.projects:
            db.session.add(Project(user_id=current_user.id, title='AI Portfolio Builder',
                category='Web App', description='A portfolio generator for prompt engineering portfolios.',
                technologies='Python, Flask, Bootstrap'))
            db.session.add(Project(user_id=current_user.id, title='Prompt Score Dashboard',
                category='Analytics', description='Dashboard visualizing prompt quality and portfolio strength.',
                technologies='Chart.js, Flask, SQLite'))

        # Add default achievements
        if not current_user.achievements:
            db.session.add(Achievement(user_id=current_user.id, title='Certified Prompt Engineer',
                achievement_type='Certification', description='Completed advanced prompt engineering certification.'))
            db.session.add(Achievement(user_id=current_user.id, title='Summer AI Internship',
                achievement_type='Internship', description='Built prompt evaluation tools for an AI product team.'))

        db.session.commit()
        return jsonify({'success': True})

    elif choice == 'own':
        return jsonify({'success': True})

    return jsonify({'success': False, 'message': 'Invalid choice'})
