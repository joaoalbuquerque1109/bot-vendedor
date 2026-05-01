from dataclasses import dataclass
from pathlib import Path
import os
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / '.env')

@dataclass
class AppConfig:
    db_path: Path = BASE_DIR / 'data' / 'leads.db'
    google_maps_api_key: str = os.getenv('GOOGLE_MAPS_API_KEY', '')
    enable_email_sender: bool = os.getenv('ENABLE_EMAIL_SENDER', 'false').lower() == 'true'
    smtp_host: str = os.getenv('SMTP_HOST', '')
    smtp_port: int = int(os.getenv('SMTP_PORT', '587') or 587)
    smtp_user: str = os.getenv('SMTP_USER', '')
    smtp_password: str = os.getenv('SMTP_PASSWORD', '')
    default_daily_limit: int = int(os.getenv('DEFAULT_DAILY_LIMIT', '30'))
    safe_mode: bool = os.getenv('SAFE_MODE', 'true').lower() == 'true'
    action_delay_seconds: float = float(os.getenv('ACTION_DELAY_SECONDS', '2'))
