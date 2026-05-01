import requests

class WebsiteAnalyzer:
    def analyze(self, website: str):
        if not website:
            return {'score_boost': 40, 'notes': 'Sem site'}
        score = 0; notes = []
        try:
            r = requests.get(website, timeout=10)
            html = r.text.lower()
            if not website.startswith('https://'):
                score += 20; notes.append('Sem HTTPS')
            if 'form' not in html:
                score += 15; notes.append('Sem formulário')
            if 'whatsapp' not in html and 'wa.me' not in html:
                score += 10; notes.append('Sem WhatsApp visível')
            if 'viewport' not in html:
                score += 15; notes.append('Sem viewport responsivo')
        except Exception:
            score += 25; notes.append('Site fora do ar')
        return {'score_boost': score, 'notes': '; '.join(notes)}
