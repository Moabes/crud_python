
import os
import sqlite3


def limpar():
    """Limpa a tela do terminal."""
    os.system("cls")


def connect_db():
    """Cria/abre o banco de dados e a tabela de usuários."""
    conn = sqlite3.connect("exemplo.db")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            idade INTEGER,
            sexo TEXT
        )
        """
    )
    conn.commit()
    return conn, cursor
def voltar():
    """Pausa até que o usuário pressione Enter e limpa a tela."""
    input("Pressione Enter para voltar ao menu principal...")
    limpar()


def mostrar_menu() -> str:
    """Exibe a interface principal e retorna a opção escolhida."""
    opcao = input(
        """
(C) para adicionar um novo usuário.
(R) para ver seus dados de registro.
(U) para atualizar os dados do usuário.
(D) para deletar um usuário.
(Q) para sair.
-> """
    ).strip().upper()
    limpar()
    return opcao


def handle_create(cursor, conn):
    """Executa o fluxo de criação de usuário."""
    idinserido, nome = create_user(cursor)
    conn.commit()
    print(f"O usuário {nome} foi registrado e seu id é {idinserido}")
    voltar()


def handle_read(cursor):
    """Executa o fluxo de leitura de usuário."""
    read_user(cursor)


def handle_update(cursor, conn):
    """Executa o fluxo de atualização de usuário."""
    update_user(cursor)
    conn.commit()


def handle_delete(cursor, conn):
    """Executa o fluxo de remoção de usuário."""
    delete_user(cursor)
    conn.commit()


def handle_invalid_option():
    """Trata opções inválidas do menu."""
    print("Opção inválida.")
    voltar()


def processar_opcao(opcao, cursor, conn):
    """Escolhe uma ação com base na opção informada."""
    if opcao == "C":
        handle_create(cursor, conn)
    elif opcao == "R":
        handle_read(cursor)
    elif opcao == "U":
        handle_update(cursor, conn)
    elif opcao == "D":
        handle_delete(cursor, conn)
    else:
        handle_invalid_option()


def create_user(cursor):
    """Lê dados do usuário e adiciona ao banco."""
    print("ADICIONAR NOVO USUÁRIO")
    nome = input("Qual o seu nome? ")
    idade = int(input("Qual a sua idade? "))
    sexo = input("Qual o seu sexo (M ou F)? ").strip().upper()

    cursor.execute(
        "INSERT INTO usuarios (nome, idade, sexo) VALUES (?, ?, ?)",
        (nome, idade, sexo),
    )

    return cursor.lastrowid, nome


def read_user(cursor):
    """Lê e exibe dados de um usuário pelo ID."""
    print("DADOS DE USUÁRIOS")
    id_de_consulta = int(input("Qual o seu id: "))

    cursor.execute("SELECT * FROM usuarios WHERE id = ?", (id_de_consulta,))
    usuario = cursor.fetchone()

    if usuario:
        print(
            f"\nUsuário encontrado: nome: {usuario[1]} | idade: {usuario[2]} | sexo: {usuario[3]}"
        )
    else:
        print("❌ Usuário não encontrado.")
    voltar()

def update_user(cursor):
    """Atualiza dados de um usuário existente."""
    print("ATUALIZAR USUÁRIO")
    id_alvo = input("Digite o ID do registro que deseja atualizar: ")

    cursor.execute("SELECT nome, idade, sexo FROM usuarios WHERE id = ?", (id_alvo,))
    usuario = cursor.fetchone()

    if not usuario:
        print("❌ Erro: ID não encontrado no sistema.")
        return

    print(
        f"\nUsuário encontrado: nome: {usuario[0]} | idade: {usuario[1]} | sexo: {usuario[2]}"
    )

    novo_nome = input("Digite o novo nome (ou Enter para manter): ") or usuario[0]
    nova_idade = input("Digite uma nova idade (ou Enter para manter): ") or usuario[1]
    novo_sexo = input("Digite o sexo que deseja mudar (ou Enter para manter): ") or usuario[2]

    cursor.execute(
        "UPDATE usuarios SET nome = ?, idade = ?, sexo = ? WHERE id = ?",
        (novo_nome, nova_idade, novo_sexo, id_alvo),
    )
    print("✅ Dados atualizados com sucesso!")
    voltar()


def delete_user(cursor):
    """Remove um usuário pelo ID."""
    print("DELETAR USUÁRIO")
    id = int(input("DIGITE SEU ID: "))
    cursor.execute("DELETE FROM usuarios WHERE id = ?", (id,))
    print("USUÁRIO DELETADO COM SUCESSO")
    voltar()


def main():
    conn, cursor = connect_db()

    try:
        while True:
            opcao1 = mostrar_menu()
            if opcao1 == "Q":
                print("Saindo do cadastro de usuários. Até logo!")
                break
            processar_opcao(opcao1, cursor, conn)
    finally:
        conn.commit()
        conn.close()


if __name__ == "__main__":
    main()
