from flask import Blueprint, render_template, jsonify, request, send_file
from flask_login import login_required, current_user
from models import Prompt, PromptEvaluation, Activity, BestPrompt, db
from services.pdf_report import generate_user_report
from services.analyzer import analyze_prompt
from services.assistant import assist_prompt
from forms import AssistantForm
from datetime import datetime

main_bp = Blueprint('main', __name__, url_prefix='')

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/dashboard')
@login_required
def dashboard():
    total = Prompt.query.filter_by(user_id=current_user.id).count()
    recent_prompts = Prompt.query.filter_by(user_id=current_user.id).order_by(Prompt.created_at.desc()).limit(5).all()
    best = BestPrompt.query.join(Prompt).filter(Prompt.user_id==current_user.id).order_by(BestPrompt.score.desc()).limit(5).all()
    activities = Activity.query.filter_by(user_id=current_user.id).order_by(Activity.created_at.desc()).limit(8).all()
    avg = db.session.query(db.func.avg(PromptEvaluation.overall)).join(Prompt).filter(Prompt.user_id==current_user.id).scalar() or 0
    return render_template('dashboard.html', total=total, recent_prompts=recent_prompts, best=best, activities=activities, avg=int(avg))

@main_bp.route('/analytics/data')
@login_required
def analytics_data():
    # basic category usage
    categories = db.session.query(Prompt.category, db.func.count(Prompt.id)).filter(Prompt.user_id==current_user.id).group_by(Prompt.category).all()
    data = {c: n for c, n in categories}
    # scores distribution
    dist = db.session.query(PromptEvaluation.overall, db.func.count(PromptEvaluation.id)).join(Prompt).filter(Prompt.user_id==current_user.id).group_by(PromptEvaluation.overall).all()
    dist_dict = {score: cnt for score, cnt in dist}
    return jsonify({'categories': data, 'distribution': dist_dict})

@main_bp.route('/templates')
@login_required
def templates_library():
    return render_template('templates.html')

@main_bp.route('/analytics')
@login_required
def analytics():
    return render_template('analytics.html')

@main_bp.route('/portfolio')
@login_required
def portfolio():
    prompts = Prompt.query.filter_by(user_id=current_user.id).all()
    best = BestPrompt.query.join(Prompt).filter(Prompt.user_id==current_user.id).order_by(BestPrompt.score.desc()).all()
    return render_template('portfolio.html', prompts=prompts, best=best)

@main_bp.route('/assistant', methods=['GET','POST'])
@login_required
def assistant():
    form = AssistantForm()
    response = None
    if form.validate_on_submit():
        response = assist_prompt(
            text=form.prompt_text.data,
            category=form.category.data,
            audience=form.audience.data,
            tone=form.tone.data,
            length=form.word_count.data,
            output_format=form.output_format.data
        )
        act = Activity(user_id=current_user.id, action='Used AI assistant to refine a prompt')
        db.session.add(act)
        db.session.commit()
    return render_template('assistant.html', form=form, response=response)

@main_bp.route('/report/pdf')
@login_required
def report_pdf():
    path = generate_user_report(current_user.id)
    return send_file(path, as_attachment=True)

@main_bp.route('/analyze', methods=['POST'])
@login_required
def analyze():
    data = request.json or {}
    text = data.get('prompt_text','')
    result = analyze_prompt(text)
    # save evaluation
    p_id = data.get('prompt_id')
    if p_id:
        eval = PromptEvaluation(prompt_id=p_id, clarity=result['scores']['clarity'], specificity=result['scores']['specificity'],
                                context=result['scores']['context'], constraints=result['scores']['constraints'],
                                structure=result['scores']['structure'], overall=result['overall'], suggestions='; '.join(result['suggestions']))
        db.session.add(eval)
        db.session.commit()
        act = Activity(user_id=current_user.id, action=f'Analyzed prompt {p_id}')
        db.session.add(act)
        db.session.commit()
    return jsonify(result)
