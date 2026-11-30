from database.connection import get_connection
from entities.cavaleiro import Cavaleiro


CLASSES_PERMITIDAS = ["Guerreiro", "Mago", "Paladino"]


def validar_dados(nome, nivel, possuiDragao, classe):

    if not nome.strip():
        raise ValueError("O nome é obrigatório.")

    try:
        nivel = int(nivel)
    except ValueError:
        raise ValueError("O nível deve ser um número inteiro.")

    if nivel < 0:
        raise ValueError("O nível não pode ser negativo.")

    if possuiDragao == "s" or possuiDragao is True:
        possuiDragao = True

    elif possuiDragao == "n" or possuiDragao is False:
        possuiDragao = False

    else:
        raise ValueError("Digite S ou N para possui dragão.")

    if classe not in CLASSES_PERMITIDAS:
        raise ValueError("Classe inválida!")

    return nome.strip(), nivel, possuiDragao, classe



def create(nome, nivel, possuiDragao, classe):

    nome, nivel, possuiDragao, classe = validar_dados(
        nome, nivel, possuiDragao, classe
    )

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO cavaleiros
            (nome, nivel, possuiDragao, classe)
            VALUES (?, ?, ?, ?)
        """, (nome, nivel, possuiDragao, classe))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


def update(id, nome, nivel, possuiDragao, classe):

    nome, nivel, possuiDragao, classe = validar_dados(
        nome, nivel, possuiDragao, classe
    )

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE cavaleiros
            SET nome = ?,
                nivel = ?,
                possuiDragao = ?,
                classe = ?
            WHERE id = ?
        """, (nome, nivel, possuiDragao, classe, id))

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()
        