from types import SimpleNamespace
from models import Prompt, PromptEvaluation, db

SAMPLE_PROMPTS = [
    SimpleNamespace(id=101, title='Customer Support Prompt', prompt_text='Write a customer support response for a refund request that is polite, concise, and empathetic.', category='Business'),
    SimpleNamespace(id=102, title='Product Launch Copy', prompt_text='Create a marketing blurb for a new productivity app targeting remote teams.', category='Marketing'),
    SimpleNamespace(id=103, title='Learning Plan Prompt', prompt_text='Design a study plan for learning Python and Flask over six weeks.', category='Education')
]

SAMPLE_SKILLS = [
    SimpleNamespace(skill_name='Python', proficiency='Advanced'),
    SimpleNamespace(skill_name='Flask', proficiency='Advanced'),
    SimpleNamespace(skill_name='SQL', proficiency='Intermediate'),
    SimpleNamespace(skill_name='Prompt Engineering', proficiency='Advanced'),
    SimpleNamespace(skill_name='HTML', proficiency='Intermediate'),
    SimpleNamespace(skill_name='CSS', proficiency='Intermediate'),
    SimpleNamespace(skill_name='JavaScript', proficiency='Intermediate')
]

SAMPLE_PROJECTS = [
    SimpleNamespace(title='AI Portfolio Builder', category='Web App', description='A portfolio generator that creates professional prompt engineering portfolios from user-submitted data.', technologies='Python, Flask, Bootstrap'),
    SimpleNamespace(title='Prompt Score Dashboard', category='Analytics', description='A dashboard that visualizes prompt quality and portfolio strength through charts and metrics.', technologies='Chart.js, Flask, SQLite')
]

SAMPLE_ACHIEVEMENTS = [
    SimpleNamespace(title='Certified Prompt Engineer', achievement_type='Certification', description='Completed advanced prompt engineering certification program.'),
    SimpleNamespace(title='Summer AI Internship', achievement_type='Internship', description='Built prompt evaluation tools for an AI product team.')
]

SAMPLE_SCORES = {'prompt_score': 92, 'communication_score': 84, 'completeness_score': 96, 'overall': 89}

DEFAULT_PORTFOLIO_PAYLOAD = {
    'user': {
        'id': 1,
        'name': 'Raunak Sharma',
        'email': 'raunak.sharma@example.com',
        'password': 'Portfolio@123',
        'phone': '+91-9876543210',
        'linkedin': 'https://linkedin.com/in/raunaksharma',
        'github': 'https://github.com/raunaksharma',
        'college': 'ABC Institute of Technology',
        'degree': 'B.Tech Computer Science',
        'graduation_year': 2027,
        'created_at': '2026-06-07T10:00:00Z'
    },
    'prompts': [
        {
            'id': 1,
            'title': 'Professional Resume Generator',
            'category': 'Career',
            'prompt_text': 'Creates ATS-friendly resumes from user input.',
            'tags': ['resume', 'career', 'ats'],
            'created_at': '2026-06-07T10:00:00Z'
        },
        {
            'id': 2,
            'title': 'Portfolio Website Content Creator',
            'category': 'Content',
            'prompt_text': 'Generates portfolio website sections.',
            'tags': ['portfolio', 'website', 'content'],
            'created_at': '2026-06-07T10:10:00Z'
        },
        {
            'id': 3,
            'title': 'Interview Question Generator',
            'category': 'Education',
            'prompt_text': 'Generates interview questions based on skills.',
            'tags': ['interview', 'learning', 'practice'],
            'created_at': '2026-06-07T10:20:00Z'
        }
    ],
    'prompt_versions': [
        {
            'id': 1,
            'prompt_id': 1,
            'version_number': 1,
            'prompt_text': 'Generate a professional ATS-friendly resume using the provided user details.',
            'notes': 'Initial version',
            'created_at': '2026-06-07T10:00:00Z'
        },
        {
            'id': 2,
            'prompt_id': 2,
            'version_number': 1,
            'prompt_text': 'Generate complete portfolio website content including About, Skills, Projects, and Contact sections.',
            'notes': 'Initial version',
            'created_at': '2026-06-07T10:10:00Z'
        },
        {
            'id': 3,
            'prompt_id': 3,
            'version_number': 1,
            'prompt_text': 'Create technical interview questions based on the user\'s technology stack.',
            'notes': 'Initial version',
            'created_at': '2026-06-07T10:20:00Z'
        }
    ],
    'prompt_evaluations': [
        {
            'id': 1,
            'prompt_id': 1,
            'clarity': 90,
            'specificity': 80,
            'context': 75,
            'constraints': 70,
            'structure': 85,
            'overall': 80,
            'suggestions': 'Produces structured ATS-compliant resumes.'
        },
        {
            'id': 2,
            'prompt_id': 2,
            'clarity': 85,
            'specificity': 90,
            'context': 85,
            'constraints': 75,
            'structure': 90,
            'overall': 87,
            'suggestions': 'Excellent website content generation.'
        }
    ],
    'best_prompts': [
        {
            'id': 1,
            'prompt_id': 2,
            'score': 87,
            'saved_at': '2026-06-07T10:15:00Z'
        },
        {
            'id': 2,
            'prompt_id': 1,
            'score': 80,
            'saved_at': '2026-06-07T10:05:00Z'
        }
    ],
    'activities': [
        {
            'id': 1,
            'user_id': 1,
            'action': 'Created Prompt: Professional Resume Generator',
            'created_at': '2026-06-07T10:00:00Z'
        },
        {
            'id': 2,
            'user_id': 1,
            'action': 'Evaluated prompt: Portfolio Website Content Creator',
            'created_at': '2026-06-07T10:30:00Z'
        },
        {
            'id': 3,
            'user_id': 1,
            'action': 'Published portfolio version 1.0',
            'created_at': '2026-06-07T11:00:00Z'
        }
    ],
    'templates': [
        {
            'id': 1,
            'user_id': None,
            'name': 'Resume Builder',
            'category': 'Career',
            'template_text': 'Generate a professional resume based on user information.'
        },
        {
            'id': 2,
            'user_id': None,
            'name': 'Portfolio Creator',
            'category': 'Content',
            'template_text': 'Generate a personal portfolio website structure.'
        },
        {
            'id': 3,
            'user_id': None,
            'name': 'Interview Preparation',
            'category': 'Education',
            'template_text': 'Generate interview questions and model answers.'
        }
    ]
}

def fill_default_portfolio_payload(payload=None):
    payload = payload or {}
    data = {}

    # User defaults
    user_defaults = DEFAULT_PORTFOLIO_PAYLOAD['user'].copy()
    user_payload = payload.get('user', {})
    for key, default_value in user_defaults.items():
        data.setdefault(key, user_payload.get(key, default_value))
    data['user'] = SimpleNamespace(**data)

    # Prompts default with placeholders
    raw_prompts = payload.get('prompts', []) or DEFAULT_PORTFOLIO_PAYLOAD['prompts']
    prompts = []
    for idx, raw in enumerate(raw_prompts, start=1):
        prompt_defaults = {
            'id': raw.get('id', idx),
            'title': raw.get('title', f'Default Prompt {idx}'),
            'category': raw.get('category', 'General'),
            'prompt_text': raw.get('prompt_text', raw.get('description', 'Describe the task clearly and include output expectations.')),
            'created_at': raw.get('created_at', DEFAULT_PORTFOLIO_PAYLOAD['prompts'][idx-1]['created_at'] if idx <= len(DEFAULT_PORTFOLIO_PAYLOAD['prompts']) else ''),
            'tags': raw.get('tags', ['placeholder'])
        }
        prompts.append(SimpleNamespace(**prompt_defaults))
    data['prompts'] = prompts

    # Prompt versions
    raw_versions = payload.get('prompt_versions', []) or DEFAULT_PORTFOLIO_PAYLOAD['prompt_versions']
    versions = []
    for idx, raw in enumerate(raw_versions, start=1):
        version_defaults = {
            'id': raw.get('id', idx),
            'prompt_id': raw.get('prompt_id', raw.get('id', idx)),
            'version_number': raw.get('version_number', 1),
            'prompt_text': raw.get('prompt_text', raw.get('content', 'Save the first version of the prompt here.')),
            'notes': raw.get('notes', 'Initial version'),
            'created_at': raw.get('created_at', DEFAULT_PORTFOLIO_PAYLOAD['prompt_versions'][idx-1]['created_at'] if idx <= len(DEFAULT_PORTFOLIO_PAYLOAD['prompt_versions']) else '')
        }
        versions.append(SimpleNamespace(**version_defaults))
    data['prompt_versions'] = versions

    # Prompt evaluations
    raw_evaluations = payload.get('prompt_evaluations', []) or DEFAULT_PORTFOLIO_PAYLOAD['prompt_evaluations']
    evaluations = []
    for idx, raw in enumerate(raw_evaluations, start=1):
        eval_defaults = {
            'id': raw.get('id', idx),
            'prompt_id': raw.get('prompt_id', idx),
            'clarity': raw.get('clarity', raw.get('clarity_score', 50)),
            'specificity': raw.get('specificity', 50),
            'context': raw.get('context', 50),
            'constraints': raw.get('constraints', 50),
            'structure': raw.get('structure', 50),
            'overall': raw.get('overall', raw.get('overall_score', 50)),
            'suggestions': raw.get('suggestions', raw.get('feedback', 'Add more detail to improve prompt quality.'))
        }
        evaluations.append(SimpleNamespace(**eval_defaults))
    data['prompt_evaluations'] = evaluations

    # Best prompts
    raw_best = payload.get('best_prompts', []) or DEFAULT_PORTFOLIO_PAYLOAD['best_prompts']
    best_prompts = []
    for idx, raw in enumerate(raw_best, start=1):
        best_defaults = {
            'id': raw.get('id', idx),
            'prompt_id': raw.get('prompt_id', idx),
            'score': raw.get('score', max(50, 100 - idx * 5)),
            'saved_at': raw.get('saved_at', DEFAULT_PORTFOLIO_PAYLOAD['best_prompts'][idx-1]['saved_at'] if idx <= len(DEFAULT_PORTFOLIO_PAYLOAD['best_prompts']) else '')
        }
        best_prompts.append(SimpleNamespace(**best_defaults))
    data['best_prompts'] = best_prompts

    # Activities
    raw_activities = payload.get('activities', []) or DEFAULT_PORTFOLIO_PAYLOAD['activities']
    activities = []
    for idx, raw in enumerate(raw_activities, start=1):
        activities_defaults = {
            'id': raw.get('id', idx),
            'user_id': raw.get('user_id', data['user'].id),
            'action': raw.get('action', f"{raw.get('activity_type', 'Activity')} - {raw.get('description', 'Completed a portfolio action.')}") ,
            'created_at': raw.get('created_at', DEFAULT_PORTFOLIO_PAYLOAD['activities'][idx-1]['created_at'] if idx <= len(DEFAULT_PORTFOLIO_PAYLOAD['activities']) else '')
        }
        activities.append(SimpleNamespace(**activities_defaults))
    data['activities'] = activities

    # Templates
    raw_templates = payload.get('templates', []) or DEFAULT_PORTFOLIO_PAYLOAD['templates']
    templates = []
    for idx, raw in enumerate(raw_templates, start=1):
        template_defaults = {
            'id': raw.get('id', idx),
            'user_id': raw.get('user_id'),
            'name': raw.get('name', f'Default Template {idx}'),
            'category': raw.get('category', 'General'),
            'template_text': raw.get('template_text', raw.get('content', 'Use this template to structure prompt creation.')),
            'created_at': raw.get('created_at', '')
        }
        templates.append(SimpleNamespace(**template_defaults))
    data['templates'] = templates

    return data

def calculate_portfolio_score(user_id):
    """Calculate overall portfolio strength score"""
    prompts = Prompt.query.filter_by(user_id=user_id).all()
    if not prompts:
        return {'prompt_score': 0, 'communication_score': 0, 'completeness_score': 0, 'overall': 0}

    evaluations = PromptEvaluation.query.join(Prompt).filter(Prompt.user_id == user_id).all()
    prompt_score = int(sum(e.overall for e in evaluations) / len(evaluations)) if evaluations else 0
    clarity_scores = [e.clarity for e in evaluations if e.clarity]
    communication_score = int(sum(clarity_scores) / len(clarity_scores)) if clarity_scores else 0
    completeness_score = min(100, (len(prompts) * 10) + 40)
    overall = int((prompt_score * 0.4 + communication_score * 0.3 + completeness_score * 0.3))
    return {
        'prompt_score': prompt_score,
        'communication_score': communication_score,
        'completeness_score': completeness_score,
        'overall': overall
    }

def get_portfolio_data(user):
    """Get all portfolio data for a user"""
    prompts = Prompt.query.filter_by(user_id=user.id).order_by(Prompt.created_at.desc()).all()
    skills = list(user.skills)
    projects = list(user.projects)
    achievements = list(user.achievements)

    prompt_scores = {}
    for p in prompts:
        evaluations = PromptEvaluation.query.filter_by(prompt_id=p.id).all()
        if evaluations:
            prompt_scores[p.id] = int(sum(e.overall for e in evaluations) / len(evaluations))
        else:
            prompt_scores[p.id] = 0

    if not prompts:
        prompts = SAMPLE_PROMPTS
        prompt_scores = {p.id: 92 + idx * -2 for idx, p in enumerate(SAMPLE_PROMPTS)}

    if not skills:
        skills = SAMPLE_SKILLS

    if not projects:
        projects = SAMPLE_PROJECTS

    if not achievements:
        achievements = SAMPLE_ACHIEVEMENTS

    actual_prompt_data = Prompt.query.filter_by(user_id=user.id).first()
    has_actual_data = bool(user.skills or user.projects or user.achievements or actual_prompt_data)
    scores = calculate_portfolio_score(user.id) if has_actual_data else SAMPLE_SCORES

    return {
        'user': user,
        'prompts': prompts,
        'prompt_scores': prompt_scores,
        'skills': skills,
        'projects': projects,
        'achievements': achievements,
        'scores': scores
    }
