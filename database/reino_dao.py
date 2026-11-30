

class DAO:


CREATE TABLE produto (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    preco REAL,
    disponivel INTEGER,
    categoria TEXT
)