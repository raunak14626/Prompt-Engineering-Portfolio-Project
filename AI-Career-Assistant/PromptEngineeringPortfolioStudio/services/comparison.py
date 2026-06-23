from services.analyzer import analyze_prompt

def compare_prompts(a_text: str, b_text: str) -> dict:
    a = analyze_prompt(a_text)
    b = analyze_prompt(b_text)
    diff = {
        'a': a,
        'b': b,
        'better': 'A' if a['overall'] >= b['overall'] else 'B'
    }
    return diff
