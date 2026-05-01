import tkinter as tk
from tkinter import ttk

class LeadTable(ttk.Treeview):
    def __init__(self, master):
        cols=('Empresa','Telefone','Email','Site','Cidade','Score','Status','Última ação')
        super().__init__(master, columns=cols, show='headings', height=12)
        for c in cols:
            self.heading(c, text=c)
            self.column(c, width=120)

    def load(self, leads):
        for i in self.get_children(): self.delete(i)
        for row in leads:
            self.insert('', tk.END, values=(row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8]))
