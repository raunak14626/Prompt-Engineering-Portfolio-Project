from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from models import db, Skill, Project, Achievement
from forms import ProfileForm, SkillForm, ProjectForm, AchievementForm
from services.portfolio_generator import DEFAULT_PORTFOLIO_PAYLOAD

profiles_bp = Blueprint('profiles', __name__, url_prefix='/profile')

@profiles_bp.route('/', methods=['GET', 'POST'])
@login_required
def edit_profile():
    form = ProfileForm()
    if form.validate_on_submit():
        current_user.name = form.name.data
        current_user.email = form.email.data
        current_user.phone = form.phone.data
        current_user.linkedin = form.linkedin.data
        current_user.github = form.github.data
        current_user.college = form.college.data
        current_user.degree = form.degree.data
        current_user.graduation_year = form.graduation_year.data
        db.session.commit()
        flash('Profile updated successfully', 'success')
        return redirect(url_for('profiles.edit_profile'))
    elif request.method == 'GET':
        form.name.data = current_user.name
        form.email.data = current_user.email
        form.phone.data = current_user.phone
        form.linkedin.data = current_user.linkedin
        form.github.data = current_user.github
        form.college.data = current_user.college
        form.degree.data = current_user.degree
        form.graduation_year.data = current_user.graduation_year
    return render_template('profile/edit.html', form=form)

@profiles_bp.route('/skills')
@login_required
def skills_list():
    skills = Skill.query.filter_by(user_id=current_user.id).all()
    form = SkillForm()
    return render_template('profile/skills.html', skills=skills, form=form)

@profiles_bp.route('/skills/add', methods=['POST'])
@login_required
def add_skill():
    form = SkillForm()
    if form.validate_on_submit():
        skill = Skill(user_id=current_user.id, skill_name=form.skill_name.data, proficiency=form.proficiency.data)
        db.session.add(skill)
        db.session.commit()
        flash(f'Skill "{form.skill_name.data}" added', 'success')
    return redirect(url_for('profiles.skills_list'))

@profiles_bp.route('/skills/<int:skill_id>/delete', methods=['POST'])
@login_required
def delete_skill(skill_id):
    skill = Skill.query.get_or_404(skill_id)
    if skill.user_id != current_user.id:
        flash('Unauthorized', 'danger')
        return redirect(url_for('profiles.skills_list'))
    db.session.delete(skill)
    db.session.commit()
    flash('Skill deleted', 'info')
    return redirect(url_for('profiles.skills_list'))

@profiles_bp.route('/projects')
@login_required
def projects_list():
    projects = Project.query.filter_by(user_id=current_user.id).all()
    form = ProjectForm()
    return render_template('profile/projects.html', projects=projects, form=form)

@profiles_bp.route('/projects/add', methods=['POST'])
@login_required
def add_project():
    form = ProjectForm()
    if form.validate_on_submit():
        project = Project(user_id=current_user.id, title=form.title.data, category=form.category.data,
                         description=form.description.data, technologies=form.technologies.data)
        db.session.add(project)
        db.session.commit()
        flash(f'Project "{form.title.data}" added', 'success')
    return redirect(url_for('profiles.projects_list'))

@profiles_bp.route('/projects/<int:project_id>/delete', methods=['POST'])
@login_required
def delete_project(project_id):
    project = Project.query.get_or_404(project_id)
    if project.user_id != current_user.id:
        flash('Unauthorized', 'danger')
        return redirect(url_for('profiles.projects_list'))
    db.session.delete(project)
    db.session.commit()
    flash('Project deleted', 'info')
    return redirect(url_for('profiles.projects_list'))

@profiles_bp.route('/achievements')
@login_required
def achievements_list():
    achievements = Achievement.query.filter_by(user_id=current_user.id).all()
    form = AchievementForm()
    return render_template('profile/achievements.html', achievements=achievements, form=form)

@profiles_bp.route('/achievements/add', methods=['POST'])
@login_required
def add_achievement():
    form = AchievementForm()
    if form.validate_on_submit():
        achievement = Achievement(user_id=current_user.id, achievement_type=form.achievement_type.data,
                                 title=form.title.data, description=form.description.data)
        db.session.add(achievement)
        db.session.commit()
        flash(f'Achievement "{form.title.data}" added', 'success')
    return redirect(url_for('profiles.achievements_list'))

@profiles_bp.route('/achievements/<int:achievement_id>/delete', methods=['POST'])
@login_required
def delete_achievement(achievement_id):
    achievement = Achievement.query.get_or_404(achievement_id)
    if achievement.user_id != current_user.id:
        flash('Unauthorized', 'danger')
        return redirect(url_for('profiles.achievements_list'))
    db.session.delete(achievement)
    db.session.commit()
    flash('Achievement deleted', 'info')
    return redirect(url_for('profiles.achievements_list'))

# ── Wizard route ──
@profiles_bp.route('/edit/wizard')
@login_required
def edit_wizard():
    """Step-by-step portfolio editing wizard."""
    defaults = DEFAULT_PORTFOLIO_PAYLOAD
    pd = defaults['user']

    # Pre-fill form with defaults as placeholders if user data is empty
    profile_form = ProfileForm()
    profile_form.name.data = current_user.name or pd.get('name', '')
    profile_form.email.data = current_user.email or pd.get('email', '')
    profile_form.phone.data = current_user.phone or pd.get('phone', '')
    profile_form.linkedin.data = current_user.linkedin or pd.get('linkedin', '')
    profile_form.github.data = current_user.github or pd.get('github', '')
    profile_form.college.data = current_user.college or pd.get('college', '')
    profile_form.degree.data = current_user.degree or pd.get('degree', '')
    profile_form.graduation_year.data = current_user.graduation_year or pd.get('graduation_year', '')

    skill_form = SkillForm()
    project_form = ProjectForm()
    achievement_form = AchievementForm()

    return render_template('profile/wizard.html',
        profile_form=profile_form,
        skill_form=skill_form,
        project_form=project_form,
        achievement_form=achievement_form)

@profiles_bp.route('/edit/wizard/save-profile', methods=['POST'])
@login_required
def wizard_save_profile():
    form = ProfileForm()
    if form.validate_on_submit():
        current_user.name = form.name.data
        current_user.email = form.email.data
        current_user.phone = form.phone.data
        current_user.linkedin = form.linkedin.data
        current_user.github = form.github.data
        current_user.college = form.college.data
        current_user.degree = form.degree.data
        current_user.graduation_year = form.graduation_year.data
        db.session.commit()
        return jsonify({'success': True})
    errors = {field: err[0] for field, err in form.errors.items()}
    return jsonify({'success': False, 'errors': errors})

@profiles_bp.route('/edit/wizard/save-skill', methods=['POST'])
@login_required
def wizard_save_skill():
    form = SkillForm()
    if form.validate_on_submit():
        skill = Skill(user_id=current_user.id, skill_name=form.skill_name.data, proficiency=form.proficiency.data)
        db.session.add(skill)
        db.session.commit()
        return jsonify({'success': True})
    errors = {field: err[0] for field, err in form.errors.items()}
    return jsonify({'success': False, 'errors': errors})

@profiles_bp.route('/edit/wizard/save-project', methods=['POST'])
@login_required
def wizard_save_project():
    form = ProjectForm()
    if form.validate_on_submit():
        project = Project(user_id=current_user.id, title=form.title.data, category=form.category.data,
                         description=form.description.data, technologies=form.technologies.data)
        db.session.add(project)
        db.session.commit()
        return jsonify({'success': True})
    errors = {field: err[0] for field, err in form.errors.items()}
    return jsonify({'success': False, 'errors': errors})

@profiles_bp.route('/edit/wizard/save-achievement', methods=['POST'])
@login_required
def wizard_save_achievement():
    form = AchievementForm()
    if form.validate_on_submit():
        achievement = Achievement(user_id=current_user.id, achievement_type=form.achievement_type.data,
                                 title=form.title.data, description=form.description.data)
        db.session.add(achievement)
        db.session.commit()
        return jsonify({'success': True})
    errors = {field: err[0] for field, err in form.errors.items()}
    return jsonify({'success': False, 'errors': errors})
