TEMPLATES = {
    'informal': 'Oi! Vi a {empresa} e notei oportunidades para melhorar presença digital com site mais rápido, WhatsApp e automações simples. Posso te mostrar ideias práticas?',
    'profissional': 'Olá, tudo bem? Analisei a {empresa} e identifiquei oportunidades de evolução digital com website otimizado, captação e automações. Posso compartilhar sugestões objetivas?',
    'direta': 'Olá! A {empresa} pode aumentar conversões com melhorias no site, integração com WhatsApp e automações. Quer ver um plano rápido?',
    'consultiva': 'Olá! Observei a {empresa} e vejo potencial de crescimento com melhorias em site, UX, captação de leads e automações. Posso enviar um diagnóstico inicial sem compromisso.'
}

class MessageGenerator:
    def generate(self, lead: dict, tone: str = 'consultiva'):
        msg = TEMPLATES.get(tone, TEMPLATES['consultiva']).format(empresa=lead.get('business_name','sua empresa'))
        return msg[:700]
