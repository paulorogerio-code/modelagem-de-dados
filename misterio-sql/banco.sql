CREATE TABLE pessoas(id INTEGER PRIMARY KEY,nome TEXT,cargo TEXT,cracha_ativo INTEGER,mochila TEXT);
CREATE TABLE acessos(id INTEGER PRIMARY KEY,pessoa_id INTEGER,sala TEXT,horario TEXT);
CREATE TABLE objetos(id INTEGER PRIMARY KEY,nome TEXT,local_atual TEXT,responsavel_id INTEGER);
INSERT INTO pessoas VALUES(1,'Ana','aluna',1,'vermelha'),(2,'Bruno','aluno',1,'azul'),(3,'Carla','professora',1,'preta'),(4,'Diego','visitante',0,'azul');
INSERT INTO acessos VALUES(1,1,'robótica','17:40'),(2,2,'robótica','18:20'),(3,3,'robótica','18:05'),(4,4,'robótica','18:30'),(5,2,'laboratório 2','18:35');
INSERT INTO objetos VALUES(1,'troféu','armário laboratório 2',2);
