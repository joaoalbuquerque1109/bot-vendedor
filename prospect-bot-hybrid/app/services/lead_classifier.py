from .website_analyzer import WebsiteAnalyzer

HIGH_NEED_SEGMENTS = {'escolas de inglês', 'clínicas', 'advogados', 'contabilidades', 'laboratórios'}

class LeadClassifier:
    def __init__(self):
        self.analyzer = WebsiteAnalyzer()

    def classify(self, lead: dict):
        score = 10
        if not lead.get('website'):
            score += 45
        analysis = self.analyzer.analyze(lead.get('website',''))
        score += analysis['score_boost']
        if lead.get('phone') or lead.get('email'):
            score += 10
        if lead.get('niche','').lower() in HIGH_NEED_SEGMENTS:
            score += 10
        score = max(0, min(100, score))
        temp = 'quente' if score >= 70 else 'morno' if score >= 40 else 'frio'
        return score, temp, analysis['notes']
