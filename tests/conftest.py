"""Configuration commune des tests : l'historique des scans va dans un dossier temporaire."""
import pytest


@pytest.fixture(autouse=True)
def historique_temporaire(tmp_path, monkeypatch):
    dossier = tmp_path / "historique"
    monkeypatch.setenv("ADREMEDY_HISTORIQUE", str(dossier))
    return dossier
