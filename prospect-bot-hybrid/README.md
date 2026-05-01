# prospect-bot-hybrid

Bot desktop híbrido para prospecção ética de leads B2B para serviços digitais.

## Instalação
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

## Configuração `.env`
```bash
cp .env.example .env
```
Preencha chaves sem hardcode no código.

## Execução
```bash
python run.py
```

## Google Places API
Se `GOOGLE_MAPS_API_KEY` estiver configurada, a coleta usa Text Search (`{nicho} em {cidade}`).
Sem chave, usa fallback (Playwright básico e/ou importação CSV).

## Modo seguro
Com `SAFE_MODE=true`, o sistema coleta/classifica/gera mensagens, mas envio fica manual.

## Exportar leads/mensagens
Use o botão **Exportar CSV** na interface.

## Empacotar com PyInstaller
```bash
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed run.py
```

## Compliance e segurança
- Sem spam e com limite diário configurável.
- Sem disparo automático por WhatsApp não oficial.
- Sem bypass de captcha, autenticação ou rate limit.
- Sem coleta de dados privados/sensíveis (CPF etc.).
- Coleta apenas dados comerciais públicos.
