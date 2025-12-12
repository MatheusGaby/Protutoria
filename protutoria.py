import mysql.connector

# Conexão com o banco de dados
conexao = mysql.connector.connect(
    host="localhost",      # ou IP do servidor MySQL
    user="root",           # seu usuário
    password="mestre666",  # sua senha
    database="protutoria"
)

cursor = conexao.cursor()

# Funções do sistema
def cadastrar_professor():
    matricula = input("Digite a matrícula do professor: ")
    nome = input("Digite o nome do professor: ")
    disciplina = input("Digite a disciplina: ")
    
    sql = "INSERT INTO professores (matricula, nome, disciplina) VALUES (%s, %s, %s)"
    valores = (matricula, nome, disciplina)
    
    try:
        cursor.execute(sql, valores)
        conexao.commit()
        print("Professor cadastrado com sucesso!\n")
    except mysql.connector.Error as err:
        print("Erro:", err)

def deletar_professor():
    matricula = input("Digite a matrícula do professor que deseja deletar: ")
    
    sql = "DELETE FROM professores WHERE matricula = %s"
    try:
        cursor.execute(sql, (matricula,))
        conexao.commit()
        if cursor.rowcount > 0:
            print("Professor deletado com sucesso!\n")
        else:
            print("Matrícula não encontrada.\n")
    except mysql.connector.Error as err:
        print("Erro:", err)

def listar_professor():
    matricula = input("Digite a matrícula do professor (ou ENTER para listar todos): ").strip()
    
    if matricula == "":
        sql = "SELECT * FROM professores"
        cursor.execute(sql)
    else:
        sql = "SELECT * FROM professores WHERE matricula = %s"
        cursor.execute(sql, (matricula,))
    
    resultados = cursor.fetchall()
    if resultados:
        for r in resultados:
            print(f"ID: {r[0]}, Matrícula: {r[1]}, Nome: {r[2]}, Disciplina: {r[3]}")
        print()
    else:
        print("Nenhum professor encontrado.\n")

# Menu principal
def menu():
    while True:
        print("===== Sistema Protutoria =====")
        print("1. Cadastrar professor")
        print("2. Deletar professor")
        print("3. Listar professor(es)")
        print("4. Sair")
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            cadastrar_professor()
        elif opcao == "2":
            deletar_professor()
        elif opcao == "3":
            listar_professor()
        elif opcao == "4":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida!\n")

# Executar o sistema
menu()

# Fechar conexão
cursor.close()
conexao.close()
