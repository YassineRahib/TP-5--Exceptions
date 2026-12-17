import unittest
import tempfile
from pathlib import Path

from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)


class TestCSV(unittest.TestCase):

    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)
        self.chemin = Path(self.dossier.name) / "test.csv"

    def creer_csv(self, contenu):
        self.chemin.write_text(contenu, encoding="utf-8")

    def test_csv_valide(self):

        self.creer_csv(
            "id;nom;prix\n"
            "1;Clavier;250\n"
            "2;Souris;150\n"
            "3;Ecran;1200\n"
        )

        articles = charger_csv(self.chemin)

        self.assertEqual(len(articles), 3)
        self.assertEqual(articles[0]["prix"], 250.0)

    def test_fichier_absent(self):

        with self.assertRaises(FichierIntrouvableException):
            charger_csv(self.chemin)

    def test_prix_texte(self):

        self.creer_csv("1;Clavier;abc\n")

        with self.assertRaises(LigneInvalideException):
            charger_csv(self.chemin)

    def test_prix_negatif(self):

        self.creer_csv("1;Clavier;-100\n")

        with self.assertRaises(PrixNegatifException):
            charger_csv(self.chemin)

    def test_colonne_manquante(self):

        self.creer_csv("1;Clavier\n")

        with self.assertRaises(LigneInvalideException):
            charger_csv(self.chemin)

    def test_prix_nul(self):

        self.creer_csv("1;Clavier;0\n")

        with self.assertRaises(PrixNegatifException):
            charger_csv(self.chemin)

    def test_ligne_vide(self):

        self.creer_csv(
            "id;nom;prix\n"
            "\n"
            "1;Clavier;250\n"
            "\n"
        )

        self.assertEqual(len(charger_csv(self.chemin)), 1)


if __name__ == "__main__":
    unittest.main()