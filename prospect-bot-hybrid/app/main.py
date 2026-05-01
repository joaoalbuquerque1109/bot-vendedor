import time
from .config import AppConfig
from .database import Database
from .logger import get_logger, log_queue
from .services.lead_collector import LeadCollector
from .services.lead_classifier import LeadClassifier
from .services.message_generator import MessageGenerator
from .services.scheduler_service import SchedulerService
from .utils.rate_limiter import DailyLimiter
from .ui.dashboard import Dashboard

class AppController:
    def __init__(self):
        self.config = AppConfig(); self.logger=get_logger(); self.db=Database(self.config)
        self.collector=LeadCollector(self.config,self.logger); self.classifier=LeadClassifier(); self.generator=MessageGenerator()
        self.scheduler=SchedulerService(self.routine,self.logger,delay=15); self.limiter=DailyLimiter(self.config.default_daily_limit)
        self.cached_messages=[]

    def collect_leads(self, niche, city, limit):
        leads=self.collector.collect(niche, city, limit)
        for lead in leads:
            if not self.limiter.allow(): self.logger.warning('Limite diário atingido.'); break
            self.db.upsert_lead(lead); time.sleep(self.config.action_delay_seconds)
        self.logger.info(f'{len(leads)} leads processados.')

    def classify_leads(self):
        conn=self.db.connect(); cur=conn.cursor(); cur.execute('SELECT id,business_name,niche,city,phone,email,website FROM leads WHERE status IN ("novo","qualificado")')
        for lid,b,n,c,p,e,w in cur.fetchall():
            score,temp,notes = self.classifier.classify({'business_name':b,'niche':n,'city':c,'phone':p,'email':e,'website':w})
            cur.execute('UPDATE leads SET score=?,status=?,notes=?,updated_at=CURRENT_TIMESTAMP WHERE id=?',(score,'qualificado',f'{temp}: {notes}',lid))
        conn.commit(); conn.close(); self.logger.info('Classificação finalizada.')

    def generate_messages(self):
        conn=self.db.connect(); cur=conn.cursor(); cur.execute('SELECT id,business_name,niche,city,phone,email,website,score,status,notes FROM leads WHERE status="qualificado"')
        self.cached_messages=[]
        for row in cur.fetchall():
            lead={'business_name':row[1], 'niche':row[2]}
            msg=self.generator.generate(lead,'consultiva')
            cur.execute('INSERT INTO messages (lead_id,channel,message,status,created_at) VALUES (?,?,?,"gerada",CURRENT_TIMESTAMP)',(row[0],'manual',msg))
            cur.execute('UPDATE leads SET status="mensagem_gerada", updated_at=CURRENT_TIMESTAMP WHERE id=?',(row[0],))
            self.cached_messages.append((row[0],row[1],'manual',msg,'gerada'))
        conn.commit(); conn.close(); self.logger.info('Mensagens geradas.')

    def get_messages_for_export(self): return self.cached_messages
    def get_first_message(self): return self.cached_messages[0][3] if self.cached_messages else ''
    def routine(self): self.logger.info('Executando rotina agendada (sem envio automático).')
    def start_scheduler(self): self.scheduler.start()
    def stop_scheduler(self): self.scheduler.stop()

    def run(self):
        ui=Dashboard(self)
        def tick():
            while not log_queue.empty(): ui.log(log_queue.get())
            ui.refresh(self.db.fetch_leads())
            ui.after(1000, tick)
        tick(); ui.mainloop()
