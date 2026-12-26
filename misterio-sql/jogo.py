import sqlite3
con=sqlite3.connect(':memory:')
con.executescript(open('banco.sql').read())
print(con.execute("SELECT nome FROM pessoas WHERE mochila='azul' AND cracha_ativo=1").fetchall())
