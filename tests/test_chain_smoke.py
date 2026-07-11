"""Smoke test — a cadeia lembra, recorda e persiste (hermético via MYCORRHIZA_DB)."""
import os
import tempfile
import unittest
from pathlib import Path

_TMP = tempfile.mkdtemp()
os.environ["MYCORRHIZA_DB"] = str(Path(_TMP) / "chain.db")

from mycorrhiza import server  # noqa: E402  # importa DEPOIS de fixar o env


class TestChainSmoke(unittest.TestCase):
    def test_remember_recall_e_status(self):
        r1 = server.remember("primeiro elo do teste — a floresta comeca", ["teste", "genese"])
        self.assertIn("#1", r1)
        r2 = server.remember("segundo elo — o fungo conecta as arvores", ["teste"])
        self.assertIn("#2", r2)
        rec = server.recall(query="fungo")
        self.assertIn("segundo elo", rec)
        rec_tag = server.recall(tag="genese")
        self.assertIn("primeiro elo", rec_tag)
        status = server.chain_status()
        self.assertIsInstance(status, str)
        self.assertGreater(len(status), 0)

    def test_env_override_e_hermetico(self):
        self.assertTrue(Path(os.environ["MYCORRHIZA_DB"]).exists(),
                        "chain.db deveria nascer no diretorio temporario, nao em ~/.mycorrhiza")
