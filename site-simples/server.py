"""Servidor local do VídeoHub.

Execute: python server.py
Depois abra: http://localhost:8000
"""

from __future__ import annotations

import json
import sqlite3
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

PORTA = 8000
PASTA_SITE = Path(__file__).parent
BANCO = PASTA_SITE / "videohub.db"


def preparar_banco() -> None:
    with sqlite3.connect(BANCO) as conexao:
        conexao.execute(
            """
            CREATE TABLE IF NOT EXISTS visualizacoes (
                video_id TEXT PRIMARY KEY,
                total INTEGER NOT NULL DEFAULT 0
            )
            """
        )


def total_de_visualizacoes(video_id: str) -> int:
    with sqlite3.connect(BANCO) as conexao:
        linha = conexao.execute(
            "SELECT total FROM visualizacoes WHERE video_id = ?", (video_id,)
        ).fetchone()
    return linha[0] if linha else 0


def registrar_visualizacao(video_id: str) -> int:
    with sqlite3.connect(BANCO) as conexao:
        conexao.execute(
            "INSERT INTO visualizacoes(video_id, total) VALUES (?, 1) "
            "ON CONFLICT(video_id) DO UPDATE SET total = total + 1",
            (video_id,),
        )
    return total_de_visualizacoes(video_id)


class VideoHubHandler(SimpleHTTPRequestHandler):
    """Entrega os arquivos do site e uma API JSON simples."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=PASTA_SITE, **kwargs)

    def enviar_json(self, dados: dict, status: HTTPStatus = HTTPStatus.OK) -> None:
        corpo = json.dumps(dados).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self) -> None:
        rota = urlparse(self.path).path
        if rota.startswith("/api/videos/") and rota.endswith("/views"):
            video_id = rota.split("/")[3]
            self.enviar_json({"video_id": video_id, "views": total_de_visualizacoes(video_id)})
            return
        super().do_GET()

    def do_POST(self) -> None:
        rota = urlparse(self.path).path
        if rota.startswith("/api/videos/") and rota.endswith("/view"):
            video_id = rota.split("/")[3]
            self.enviar_json({"video_id": video_id, "views": registrar_visualizacao(video_id)})
            return
        self.enviar_json({"erro": "Rota não encontrada"}, HTTPStatus.NOT_FOUND)


if __name__ == "__main__":
    preparar_banco()
    endereco = ("", PORTA)
    print(f"VídeoHub disponível em http://localhost:{PORTA}")
    ThreadingHTTPServer(endereco, VideoHubHandler).serve_forever()
