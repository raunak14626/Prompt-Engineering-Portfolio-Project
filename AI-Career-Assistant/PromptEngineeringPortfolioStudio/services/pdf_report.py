import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from models import User, Prompt, BestPrompt, db
from datetime import datetime

def generate_user_report(user_id: int) -> str:
    user = User.query.get(user_id)
    timestamp = datetime.utcnow().strftime('%Y%m%d%H%M%S')
    out_dir = os.path.join(os.path.dirname(__file__), '..', 'reports')
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f'report_{user_id}_{timestamp}.pdf')
    c = canvas.Canvas(path, pagesize=letter)
    width, height = letter
    c.setFont('Helvetica-Bold', 16)
    c.drawString(40, height-40, f'Prompt Engineering Portfolio - {user.name}')
    c.setFont('Helvetica', 12)
    c.drawString(40, height-70, f'Email: {user.email}')
    c.drawString(40, height-90, f'Date: {datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")}')

    y = height - 130
    c.setFont('Helvetica-Bold', 14)
    c.drawString(40, y, 'Top Prompts')
    y -= 20
    bests = BestPrompt.query.join(Prompt).filter(Prompt.user_id==user_id).order_by(BestPrompt.score.desc()).limit(10).all()
    c.setFont('Helvetica', 11)
    for b in bests:
        prompt = Prompt.query.get(b.prompt_id)
        txt = (prompt.title[:80] + '...') if len(prompt.title) > 80 else prompt.title
        c.drawString(50, y, f'- {txt} (Score: {b.score})')
        y -= 16
        if y < 60:
            c.showPage()
            y = height - 40

    c.showPage()
    c.save()
    return os.path.abspath(path)
