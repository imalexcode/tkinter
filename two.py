import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

conexao = sqlite3.connect("cadastro.db")
cursor = conexao.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS pessoas(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    endereco TEXT NOT NULL
)
""")
conexao.commit()

def salvardados():
    nome = entry_nome.get().strip()
    endereco = entry_endereco.get().strip()
    
    if not nome or not endereco:
        messagebox.showwarning("Atenção","Preencha nome e endereço")
        return
    cursor.execute(
        "INSERT INTO pessoas (nome, endereco) VALUES (?, ?)", (nome, endereco)
    )
    conexao.commit()
    entry_nome.delete(0, tk.END)
    entry_endereco.delete(0, tk.END)
    
    carregar_dados()
    messagebox.showinfo("Massa","Salvou!")
def carregar_dados():
    for item in tree.get_children():
        tree.delete(item)
    cursor.execute("SELECT id, nome, endereco FROM pessoas")
    registros = cursor.fetchall()
    
    for registro in registros:
        tree.insert("", tk.END, values=registro)
        
def fechar_aplicacao():
    conexao.close()
    janela.destroy()
    
janela = tk.Tk()
janela.title("Cadastro")
janela.geometry("700x400")

label_nome = tk.Label(janela, text="Nome:")
label_nome.pack(pady=(10,0))
entry_nome=tk.Entry(janela, width=50)
entry_nome.pack(pady=5)
label_endereco = tk.Label(janela, text="Endereço")
label_endereco.pack(pady=(10,0))
entry_endereco = tk.Entry(janela, width=50)
entry_endereco.pack(pady=5)
botao_salvar=tk.Button(janela, text="Salvar", command=salvardados)
botao_salvar.pack(pady=10)

colunas = ("ID", "Nome", "Endereço")
tree = ttk.Treeview(janela, columns=colunas, show="headings", height=10)
tree.heading("ID", text="ID")
tree.heading("Nome", text="Nome")
tree.heading("Endereço", text="Endereço")

tree.column("ID", width=50, anchor="center" )
tree.column("Nome", width=200)
tree.column("Endereço", width=400)
tree.pack(pady=10, fill="both", expand=True)
carregar_dados()
janela.protocol("WM_DELETE_WINDOW", fechar_aplicacao)
janela.mainloop()