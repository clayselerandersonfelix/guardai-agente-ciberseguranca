import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from agent import app


class TestMigracaoDeSenhas(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database = Path(self.temp_dir.name) / "banco_de_dados.db"
        with closing(sqlite3.connect(self.database)) as conexao:
            conexao.execute(
                "CREATE TABLE usuarios ("
                "username TEXT UNIQUE NOT NULL, password TEXT NOT NULL)"
            )
            conexao.executemany(
                "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                [("ana", "senha-legada"), ("bia", "senha-legada")],
            )
            conexao.commit()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_migra_senhas_e_login_verifica_hash(self):
        app.migrar_senhas(str(self.database))

        with closing(sqlite3.connect(self.database)) as conexao:
            usuarios = conexao.execute(
                "SELECT username, password, password_hash "
                "FROM usuarios ORDER BY username"
            ).fetchall()

        self.assertEqual([linha[1] for linha in usuarios], ["", ""])
        hashes = [linha[2] for linha in usuarios]
        self.assertTrue(all(valor.startswith("pbkdf2_sha256$") for valor in hashes))
        self.assertNotEqual(hashes[0], hashes[1])
        self.assertEqual(
            app.fazer_login("ana", "senha-legada", str(self.database)),
            "Acesso Permitido!",
        )
        self.assertEqual(
            app.fazer_login("ana", "senha-incorreta", str(self.database)),
            "Acesso Negado.",
        )
        self.assertEqual(
            app.fazer_login("ana' OR 1=1 --", "x", str(self.database)),
            "Acesso Negado.",
        )

    def test_migracao_e_idempotente(self):
        app.migrar_senhas(str(self.database))
        with closing(sqlite3.connect(self.database)) as conexao:
            hash_original = conexao.execute(
                "SELECT password_hash FROM usuarios WHERE username = ?", ("ana",)
            ).fetchone()[0]

        app.migrar_senhas(str(self.database))
        with closing(sqlite3.connect(self.database)) as conexao:
            hash_atual = conexao.execute(
                "SELECT password_hash FROM usuarios WHERE username = ?", ("ana",)
            ).fetchone()[0]

        self.assertEqual(hash_atual, hash_original)


if __name__ == "__main__":
    unittest.main()
