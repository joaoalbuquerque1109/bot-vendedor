import smtplib
from email.mime.text import MIMEText

class OutreachSender:
    def __init__(self, config, logger):
        self.config=config; self.logger=logger

    def send_email(self, to_email: str, subject: str, body: str):
        if not self.config.enable_email_sender:
            self.logger.warning('Envio SMTP desativado por configuração.')
            return False
        msg = MIMEText(body)
        msg['Subject']=subject; msg['From']=self.config.smtp_user; msg['To']=to_email
        with smtplib.SMTP(self.config.smtp_host, self.config.smtp_port) as server:
            server.starttls(); server.login(self.config.smtp_user, self.config.smtp_password); server.send_message(msg)
        return True
