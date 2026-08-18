-- Estrutura de dados do VídeoHub (SQLite)
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS categorias (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL UNIQUE,
    descricao TEXT
);

CREATE TABLE IF NOT EXISTS canais (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    avatar_url TEXT,
    criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS videos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    descricao TEXT,
    arquivo_url TEXT NOT NULL,
    thumbnail_url TEXT,
    duracao_segundos INTEGER NOT NULL DEFAULT 0 CHECK (duracao_segundos >= 0),
    canal_id INTEGER NOT NULL,
    categoria_id INTEGER NOT NULL,
    publicado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (canal_id) REFERENCES canais(id) ON DELETE CASCADE,
    FOREIGN KEY (categoria_id) REFERENCES categorias(id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS visualizacoes (
    video_id INTEGER PRIMARY KEY,
    total INTEGER NOT NULL DEFAULT 0 CHECK (total >= 0),
    FOREIGN KEY (video_id) REFERENCES videos(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_videos_categoria ON videos(categoria_id);
CREATE INDEX IF NOT EXISTS idx_videos_canal ON videos(canal_id);
CREATE INDEX IF NOT EXISTS idx_videos_publicado_em ON videos(publicado_em DESC);

-- Categorias iniciais do site
INSERT OR IGNORE INTO categorias (nome) VALUES
    ('Tecnologia'),
    ('Música'),
    ('Design'),
    ('Viagem');
