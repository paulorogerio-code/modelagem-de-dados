"""Mistério SQL: quem levou o troféu da sala de robótica?

O aluno escreve consultas SQL de verdade contra o banco (banco.sql),
cruza as 10 pistas e acusa no final. O SQL continua sendo o coração
do jogo; o Python só executa e mostra o resultado.
Conceitos: SELECT, WHERE, JOIN, sqlite3.
"""

import sqlite3
from pathlib import Path

SUSPEITOS = ["Ana", "Bruno", "Carla", "Diego"]


def abrir_banco():
    caminho = Path(__file__).with_name("banco.sql")
    con = sqlite3.connect(":memory:")
    con.executescript(caminho.read_text(encoding="utf-8"))
    return con


def consultar(con):
    print("\nTabelas: pessoas(id, nome, cargo, cracha_ativo, mochila)")
    print("         acessos(id, pessoa_id, sala, horario)")
    print("         objetos(id, nome, local_atual, responsavel_id)")
    print("Escreva consultas SELECT. Digite 'acusar' quando souber quem foi.")
    print("Exemplo para começar: SELECT * FROM pessoas;")
    while True:
        sql = input("\nSQL> ").strip()
        if sql.lower() == "acusar":
            return
        if not sql.lower().startswith("select"):
            print("Só consultas SELECT, detetive. Nada de apagar evidências.")
            continue
        try:
            linhas = con.execute(sql.rstrip(";")).fetchall()
            for linha in linhas:
                print(" ", linha)
            if not linhas:
                print("  (nenhum resultado)")
        except sqlite3.Error as erro:
            print("  Erro na consulta:", erro)


def acusar():
    print("\n--- Suspeitos ---")
    for i, nome in enumerate(SUSPEITOS, start=1):
        print(f"{i}. {nome}")
    escolha = input("Quem levou o troféu? (número) ").strip()
    if escolha.isdigit() and SUSPEITOS[int(escolha) - 1] == "Bruno":
        print("\nCorreto! Mochila azul, crachá ativo, robótica às 18:20 e laboratório 2 depois.")
        print("A prova é a consulta que cruza pessoas, acessos e objetos com JOIN.")
    else:
        print("\nNão foi essa pessoa. Cruze mochila, crachá, horário e o objeto antes de acusar.")


def main():
    print("O troféu sumiu da sala de robótica entre 18h e 19h.")
    print("Leia as 10 pistas em pistas.md e interrogue o banco com SQL.")
    con = abrir_banco()
    consultar(con)
    acusar()


if __name__ == "__main__":
    main()
