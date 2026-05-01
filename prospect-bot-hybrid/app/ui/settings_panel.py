import customtkinter as ctk

class SettingsPanel(ctk.CTkFrame):
    def __init__(self, master, daily_limit):
        super().__init__(master)
        self.niche = ctk.StringVar(value='escolas de inglês')
        self.city = ctk.StringVar(value='São Paulo')
        self.limit = ctk.IntVar(value=daily_limit)
        ctk.CTkLabel(self, text='Nicho').grid(row=0,column=0,sticky='w')
        ctk.CTkEntry(self, textvariable=self.niche).grid(row=0,column=1,sticky='ew')
        ctk.CTkLabel(self, text='Cidade/Região').grid(row=1,column=0,sticky='w')
        ctk.CTkEntry(self, textvariable=self.city).grid(row=1,column=1,sticky='ew')
        ctk.CTkLabel(self, text='Máx. leads/dia').grid(row=2,column=0,sticky='w')
        ctk.CTkEntry(self, textvariable=self.limit).grid(row=2,column=1,sticky='ew')
        self.grid_columnconfigure(1, weight=1)
