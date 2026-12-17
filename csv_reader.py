import csv
import math


class CsvException(Exception):
    pass


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


def charger_csv(chemin):

    articles = []

    try:
        with open(chemin, "r", encoding="utf-8-sig", newline="") as fichier:

            lecteur = csv.reader(fichier, delimiter=";", strict=True)

            premiere_ligne = True

            for ligne in lecteur:

                numero = lecteur.line_num

                if not ligne or all(not valeur.strip() for valeur in ligne):
                    continue

                ligne = [valeur.strip() for valeur in ligne]

                if premiere_ligne:
                    premiere_ligne = False

                    if ligne == ["id", "nom", "prix"]:
                        continue

                if len(ligne) != 3:
                    raise LigneInvalideException(
                        f"Ligne {numero} : trois colonnes attendues."
                    )

                identifiant, nom, prix = ligne

                if not identifiant or not nom:
                    raise LigneInvalideException(
                        f"Ligne {numero} : id ou nom manquant."
                    )

                try:
                    prix = float(prix)

                except ValueError:
                    raise LigneInvalideException(
                        f"Ligne {numero} : le prix doit être numérique."
                    ) from None

                if not math.isfinite(prix):
                    raise LigneInvalideException(
                        f"Ligne {numero} : prix non fini."
                    )

                if prix <= 0:
                    raise PrixNegatifException(
                        f"Ligne {numero} : le prix doit être strictement positif."
                    )

                articles.append({
                    "id": identifiant,
                    "nom": nom,
                    "prix": prix
                })

    except FileNotFoundError:
        raise FichierIntrouvableException(
            f"Le fichier '{chemin}' est introuvable."
        ) from None

    except (csv.Error, UnicodeError) as e:
        raise LigneInvalideException(
            f"Format CSV invalide : {e}"
        ) from e

    except OSError as e:
        raise CsvException(
            f"Impossible de lire le fichier : {e}"
        ) from e

    return articles