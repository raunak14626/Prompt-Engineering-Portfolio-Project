from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, Prompt, PromptVersion, BestPrompt, Activity
from forms import PromptForm, VersionForm

prompts_bp = Blueprint('prompts', __name__, url_prefix='/prompts')

@prompts_bp.route('/')
@login_required
def list_prompts():
    q = request.args.get('q')
    cat = request.args.get('category')
    query = Prompt.query.filter_by(user_id=current_user.id)
    if q:
        query = query.filter(Prompt.title.ilike(f'%{q}%') | Prompt.prompt_text.ilike(f'%{q}%'))
    if cat:
        query = query.filter_by(category=cat)
    prompts = query.order_by(Prompt.created_at.desc()).all()
    return render_template('prompts/list.html', prompts=prompts)

@prompts_bp.route('/create', methods=['GET','POST'])
@login_required
def create_prompt():
    form = PromptForm()
    if form.validate_on_submit():
        p = Prompt(user_id=current_user.id, title=form.title.data, category=form.category.data, prompt_text=form.prompt_text.data)
        db.session.add(p)
        db.session.commit()
        # initial version
        v = PromptVersion(prompt_id=p.id, version_number=1, prompt_text=p.prompt_text)
        db.session.add(v)
        db.session.commit()
        act = Activity(user_id=current_user.id, action=f'Created prompt {p.title}')
        db.session.add(act)
        db.session.commit()
        flash('Prompt created', 'success')
        return redirect(url_for('prompts.list_prompts'))
    return render_template('prompts/form.html', form=form)

@prompts_bp.route('/<int:prompt_id>/edit', methods=['GET','POST'])
@login_required
def edit_prompt(prompt_id):
    p = Prompt.query.get_or_404(prompt_id)
    if p.user_id != current_user.id:
        flash('Unauthorized', 'danger')
        return redirect(url_for('prompts.list_prompts'))
    form = PromptForm(obj=p)
    if form.validate_on_submit():
        p.title = form.title.data
        p.category = form.category.data
        p.prompt_text = form.prompt_text.data
        db.session.commit()
        act = Activity(user_id=current_user.id, action=f'Edited prompt {p.title}')
        db.session.add(act)
        db.session.commit()
        flash('Prompt updated', 'success')
        return redirect(url_for('prompts.list_prompts'))
    return render_template('prompts/form.html', form=form, prompt=p)

@prompts_bp.route('/<int:prompt_id>/delete', methods=['POST'])
@login_required
def delete_prompt(prompt_id):
    p = Prompt.query.get_or_404(prompt_id)
    if p.user_id != current_user.id:
        flash('Unauthorized', 'danger')
        return redirect(url_for('prompts.list_prompts'))
    db.session.delete(p)
    db.session.commit()
    flash('Prompt deleted', 'info')
    return redirect(url_for('prompts.list_prompts'))

@prompts_bp.route('/<int:prompt_id>/versions', methods=['GET','POST'])
@login_required
def versions(prompt_id):
    p = Prompt.query.get_or_404(prompt_id)
    form = VersionForm()
    if form.validate_on_submit():
        latest = PromptVersion.query.filter_by(prompt_id=p.id).order_by(PromptVersion.version_number.desc()).first()
        vn = (latest.version_number + 1) if latest else 1
        v = PromptVersion(prompt_id=p.id, version_number=vn, prompt_text=form.prompt_text.data, notes=form.notes.data)
        db.session.add(v)
        db.session.commit()
        act = Activity(user_id=current_user.id, action=f'Created version {vn} for {p.title}')
        db.session.add(act)
        db.session.commit()
        flash('Version saved', 'success')
        return redirect(url_for('prompts.versions', prompt_id=p.id))
    versions = PromptVersion.query.filter_by(prompt_id=p.id).order_by(PromptVersion.version_number.desc()).all()
    return render_template('prompts/versions.html', prompt=p, versions=versions, form=form)

@prompts_bp.route('/compare', methods=['GET','POST'])
@login_required
def compare():
    a = request.args.get('a')
    b = request.args.get('b')
    a_prompt = Prompt.query.get(int(a)) if a else None
    b_prompt = Prompt.query.get(int(b)) if b else None
    result = None
    if a_prompt and b_prompt:
        from services.comparison import compare_prompts
        result = compare_prompts(a_prompt.prompt_text, b_prompt.prompt_text)
    prompts = Prompt.query.filter_by(user_id=current_user.id).all()
    return render_template('prompts/compare.html', prompts=prompts, a_prompt=a_prompt, b_prompt=b_prompt, result=result)
