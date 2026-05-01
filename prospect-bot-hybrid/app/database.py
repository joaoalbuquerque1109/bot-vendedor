import sqlite3
from datetime import datetime
from .config import AppConfig

class Database:
    def __init__(self, config: AppConfig):
        self.path = str(config.db_path)
        sqlite3.connect(self.path).close()
        self.init_db()

    def connect(self):
        return sqlite3.connect(self.path)

    def init_db(self):
        conn = self.connect(); cur = conn.cursor()
        cur.executescript('''
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            business_name TEXT NOT NULL,
            niche TEXT, city TEXT, phone TEXT, email TEXT, website TEXT,
            source TEXT, score INTEGER DEFAULT 0, status TEXT DEFAULT 'novo', notes TEXT,
            created_at TEXT, updated_at TEXT
        );
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_id INTEGER, channel TEXT, message TEXT, status TEXT,
            created_at TEXT, sent_at TEXT
        );
        CREATE TABLE IF NOT EXISTS actions_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_id INTEGER, action TEXT, detail TEXT, created_at TEXT
        );
        CREATE TABLE IF NOT EXISTS settings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            key TEXT UNIQUE, value TEXT
        );''')
        conn.commit(); conn.close()

    def upsert_lead(self, lead: dict):
        now = datetime.utcnow().isoformat()
        conn = self.connect(); cur = conn.cursor()
        cur.execute('''INSERT INTO leads (business_name,niche,city,phone,email,website,source,score,status,notes,created_at,updated_at)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?)''',(
            lead.get('business_name'),lead.get('niche'),lead.get('city'),lead.get('phone'),lead.get('email'),
            lead.get('website'),lead.get('source'),lead.get('score',0),lead.get('status','novo'),lead.get('notes',''),now,now
        ))
        conn.commit(); conn.close()

    def fetch_leads(self):
        conn=self.connect(); cur=conn.cursor(); cur.execute('SELECT id,business_name,phone,email,website,city,score,status,updated_at,niche,notes FROM leads ORDER BY id DESC')
        rows=cur.fetchall(); conn.close(); return rows
