import tkinter as tk
import sqlite3
from tkinter import font

"""BANCO DE DADOS"""
#1.Configurando o Banco de Dados
conexao = sqlite3.connect("tarefas.db")
cursor = conexao.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS tarefas(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL)""")
conexao.commit()
conexao.close()

"""CRIANDO FUNÇÕES"""
# #1. Função para cadastrar tarefas 
# def cadastrar_tarefa():
#     nome = entrada.get()
#     conexao = sqlite3.connect("tarefas.db")
#     cursor = conexao.cursor()
#     cursor.execute("INSERT INTO tarefas (nome) VALUES(?)",(nome,))
#     conexao.commit()
#     conexao.close()
#     entrada.delete(0, tk.END)

#1. Função para cadastrar tarefas refatorada
def cadastrar_tarefa():
    nome = atualizar.get().strip()
    if not nome:
        return
    conexao = sqlite3.connect("tarefas.db")
    cursor = conexao.cursor()
    cursor.execute("INSERT OR IGNORE INTO tarefas (nome) VALUES(?)", (nome,))
    conexao.commit()
    conexao.close()
    atualizar.delete(0, tk.END)
    atualizar_lista()

#2. Função para listar todas as tarefas cadastradas no Banco
def mostrar_tarefas():
    listarbox.delete(0, tk.END)
    conexao = sqlite3.connect("tarefas.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT nome FROM tarefas")
    linhas = cursor.fetchall()
    conexao.close()

    for linha in linhas:
        listarbox.insert(tk.END, linha[0])

#3. Função para Excluir um Registro da Lista
def excluir_nome():
    selecao = listarbox.curselection()
    if not selecao:
        return
    index = selecao[0]
    nome = listarbox.get(index)
    conexao = sqlite3.connect("tarefas.db")
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM tarefas WHERE nome = ?",(nome,))
    conexao.commit()
    conexao.close()
    atualizar_lista() #chamando a função atualizar

#4. Função para Atualizar a caixa de listagem com os dados atuais do Banco de Dados
def atualizar_lista():
    listarbox.delete(0, tk.END)
    conexao = sqlite3.connect("tarefas.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT nome FROM tarefas") 
    nomes = cursor.fetchall()
    conexao.close()
    for nome in nomes:
        listarbox.insert(tk.END, nome[0])

#5. Função para Atualizar uma Tarefa Selecionada
def atualizar_selecionado():
    selecionado = listarbox.curselection()
    if not selecionado:
        return
    novo_nome = atualizar.get().strip()
    if not novo_nome:                                                                                                                                               
        return
    index = selecionado[0]
    nome_atual = listarbox.get(index)
    conexao = sqlite3.connect("tarefas.db")
    cursor = conexao.cursor()
    cursor.execute("UPDATE tarefas SET nome = ? WHERE nome = ?", (novo_nome, nome_atual))
    conexao.commit()
    conexao.close()
    atualizar.delete(0, tk.END)
    mostrar_tarefas()


"""INTERFACE GRÁFICA"""
#1. Configuração da janela   
janela = tk. Tk()
janela.title("Lista de Tarefas")
janela.geometry("400x700")
titulo_principal = tk. Label (janela,
text="Agenda Escolar",
font=("Helvetica", 20)
)
titulo_principal.pack(pady=20)

#2. Criando um estilo de fonte
minha_fonte = font.Font(family="Arial", size=16)

# #3. Campo de Cadastro de Tarefas
# entrada = tk.Entry(janela, font=minha_fonte)
# entrada.pack(pady=20, padx=20, fill=tk.X)

# #4. Criando o botão Cadastrar
# cadastrar = tk.Button(
#     janela, 
#     text="Salvar", 
#     font=minha_fonte,
#     command=cadastrar_tarefa)
# cadastrar.pack(pady=20, padx=20, fill=tk.X)

    
#5. Exibindo tarefas na tela do aplicativo
#5.1 Criando o botão listar de tarefas
listar = tk.Button(janela, text="Listar Tarefas", 
                   command=mostrar_tarefas, 
                   font=("Helvetica", 14), width=20, height=2)
listar.pack(pady=10)
 
#5.2 Criando o box para mostrar as tarefas
listarbox = tk.Listbox(janela, width=40, height=7, font=("Helvetica", 20))
listarbox.pack(pady=10)

#6.Criando botão excluir registro
botao_excluir = tk.Button(janela, text="Excluir Selecionado",
                          command=excluir_nome,
                          font=("Helvetica", 14), width=20, height=1)
botao_excluir.pack(pady=5)

#7. Criando a caixa de texto de atualização
atualizar = tk.Entry(janela, font=("Helvetica", 14), width=30)
atualizar.pack(pady=10)

#8. Criando o botão Atualizar Selecionado
botao_atualizar = tk.Button(janela, text="Atualizar Selecionado",
                            command=atualizar_selecionado,
                            font=("Helvetica", 14), width=20, height=1)
botao_atualizar.pack(pady=5)

#4. Refatorando o botão cadastrar nova tarefa
cadastrar = tk.Button(janela, text="Cadastrar Nova Tarefa",
                      font=("Helvetica", 14), width=20, height=1,
                      command=cadastrar_tarefa)
cadastrar.pack(pady=5)

janela.mainloop()
