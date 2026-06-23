import re

def score_presence(condition):
    return 100 if condition else 0

def presence_percent(count, target=1):
    return min(100, int((count / target) * 100))

def analyze_prompt(text: str) -> dict:
    # Very simple rule-based analysis
    suggestions = []
    txt = text or ''
    length = len(txt)

    # Clarity: presence of clear verbs and sentence length
    clarity = 100 if length > 40 and '.' in txt else int(max(10, min(90, length)))

    # Specificity: presence of numbers, constraints, adjectives
    numbers = bool(re.search(r'\d', txt))
    specificity = 80 if numbers or 'word' in txt or 'length' in txt else 30

    # Context: mentions audience, background, scenario
    context = 70 if re.search(r'audience|for beginners|for experts|context|background', txt, re.I) else 20

    # Constraints: explicit limits like word count, format, timeframe
    constraints = 80 if re.search(r'word|characters|format|json|markdown|html|length|max|min', txt, re.I) else 10

    # Structure/formatting
    structure = 70 if re.search(r'bullet|list|steps|outline|table|headings', txt, re.I) else 30

    overall = int((clarity*0.25 + specificity*0.2 + context*0.2 + constraints*0.2 + structure*0.15)/1.0)

    # Generate suggestions
    if clarity < 50:
        suggestions.append('Make sentences clearer and add actionable verbs')
    if specificity < 50:
        suggestions.append('Add numbers, examples, or constraints (e.g., word count)')
    if context < 50:
        suggestions.append('Add target audience or background context')
    if constraints < 50:
        suggestions.append('Specify format, length, or output constraints')
    if structure < 50:
        suggestions.append('Provide formatting instructions or desired structure')

    return {
        'scores': {
            'clarity': int(clarity),
            'specificity': int(specificity),
            'context': int(context),
            'constraints': int(constraints),
            'structure': int(structure)
        },
        'overall': max(0, min(100, overall)),
        'suggestions': suggestions
    }
