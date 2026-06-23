import re
from services.analyzer import analyze_prompt

CATEGORY_ASSISTANCE = {
    'Career': 'Write a professional and results-focused career prompt that asks for resume, cover letter, or interview content.',
    'Content Writing': 'Create a content writing prompt that specifies audience, tone, structure, and word count.',
    'Coding': 'Create a coding prompt that describes the programming task, language, input/output requirements, and quality constraints.',
    'Business': 'Create a business prompt that defines the use case, audience, goal, and deliverable format.',
    'Marketing': 'Create a marketing prompt that asks for persuasive copy, audience targeting, and campaign details.',
    'Education': 'Create an educational prompt that asks for learning outcomes, audience level, and clear step-by-step explanations.',
    'Research': 'Create a research prompt that requests analysis, comparison, or evidence-based recommendations.'
}

DEFAULT_CATEGORY_PROMPT = 'Write a clear and structured prompt that includes audience, goals, output format, and constraints.'

def _normalize_text(text: str) -> str:
    return text.strip() if text else ''

def _append_clause(text: str, clause: str) -> str:
    text = text.strip()
    if not text.endswith('.'):
        text = text + '.'
    return f"{text} {clause}"

def build_assistant_prompt(category: str, audience: str, tone: str, length: str, output_format: str) -> str:
    base = CATEGORY_ASSISTANCE.get(category, DEFAULT_CATEGORY_PROMPT)
    if audience:
        base = _append_clause(base, f"Target audience: {audience}")
    if tone:
        base = _append_clause(base, f"Tone: {tone}")
    if length:
        base = _append_clause(base, f"Word count or length: {length}")
    if output_format:
        base = _append_clause(base, f"Output format: {output_format}")
    return base

def refine_prompt(text: str, category: str, audience: str, tone: str, length: str, output_format: str) -> str:
    text = _normalize_text(text)
    if not text:
        return build_assistant_prompt(category, audience, tone, length, output_format)

    if category and category not in text:
        text = _append_clause(text, f"Category: {category}")
    if audience and not re.search(r'audience|customer|user', text, re.I):
        text = _append_clause(text, f"Target audience: {audience}")
    if tone and tone.lower() not in text.lower():
        text = _append_clause(text, f"Tone: {tone}")
    if length and not re.search(r'word|length|characters|pages', text, re.I):
        text = _append_clause(text, f"Keep it around {length} words")
    if output_format and output_format.lower() not in text.lower():
        text = _append_clause(text, f"Output format: {output_format}")
    return text

def assist_prompt(text: str = '', category: str = 'General', audience: str = '', tone: str = '', length: str = '', output_format: str = '') -> dict:
    candidate = refine_prompt(text, category, audience, tone, length, output_format)
    analysis = analyze_prompt(candidate)

    suggestions = list(analysis['suggestions'])
    if text and not audience:
        suggestions.append('Add a target audience to make the prompt more focused.')
    if text and not output_format:
        suggestions.append('Specify the desired output format, such as list, paragraph, table, or JSON.')
    if text and not re.search(r'word|length|characters|pages', candidate, re.I):
        suggestions.append('Include a length or word count constraint to improve specificity.')

    templates = [
        {
            'title': 'Career Brief',
            'prompt': build_assistant_prompt('Career', 'job seekers', 'professional', '300', 'bullet points')
        },
        {
            'title': 'Portfolio Content',
            'prompt': build_assistant_prompt('Content Writing', 'hiring managers', 'engaging', '400', 'section layout')
        },
        {
            'title': 'Interview Prep',
            'prompt': build_assistant_prompt('Education', 'software developers', 'clear', '250', 'question list')
        }
    ]

    if not text:
        suggestions.append('Start by sharing your idea or goal. The assistant can turn it into a structured prompt.')

    return {
        'input_text': text,
        'refined_prompt': candidate,
        'analysis': analysis,
        'tips': [s for s in suggestions if s],
        'templates': templates
    }
