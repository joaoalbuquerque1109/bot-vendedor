import customtkinter as ctk
from tkinter import filedialog, messagebox
from .lead_table import LeadTable
from .settings_panel import SettingsPanel
from ..utils.exporters import export_messages_csv

class Dashboard(ctk.CTk):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.title('prospect-bot-hybrid')
        self.geometry('1200x720')
        self.settings = SettingsPanel(self, controller.config.default_daily_limit); self.settings.pack(fill='x', padx=8, pady=8)
        btns = ctk.CTkFrame(self); btns.pack(fill='x', padx=8)
        for label, cmd in [
            ('Buscar leads', self.collect),('Classificar leads', self.classify),('Gerar mensagens', self.generate),('Exportar CSV', self.export),('Iniciar rotina', controller.start_scheduler),('Parar rotina', controller.stop_scheduler)
        ]:
            ctk.CTkButton(btns, text=label, command=cmd).pack(side='left', padx=4, pady=4)
        self.table = LeadTable(self); self.table.pack(fill='both', expand=True, padx=8, pady=8)
        self.logbox = ctk.CTkTextbox(self, height=130); self.logbox.pack(fill='x', padx=8, pady=8)
        ctk.CTkButton(self, text='Copiar mensagem selecionada', command=self.copy_message).pack(pady=6)

    def collect(self): self.controller.collect_leads(self.settings.niche.get(), self.settings.city.get(), self.settings.limit.get())
    def classify(self): self.controller.classify_leads()
    def generate(self): self.controller.generate_messages()
    def refresh(self, leads): self.table.load(leads)
    def log(self, text): self.logbox.insert('end', text + '\n'); self.logbox.see('end')
    def export(self):
        path = filedialog.asksaveasfilename(defaultextension='.csv')
        if not path: return
        export_messages_csv(path, self.controller.get_messages_for_export())
        messagebox.showinfo('OK','Mensagens exportadas.')
    def copy_message(self):
        msg = self.controller.get_first_message()
        if msg:
            self.clipboard_clear(); self.clipboard_append(msg); messagebox.showinfo('Copiado','Mensagem copiada para clipboard.')
