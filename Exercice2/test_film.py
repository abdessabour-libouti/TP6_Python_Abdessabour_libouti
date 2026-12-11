from dataclasses import FrozenInstanceError
import json
import unittest

from film import Film, favoris_to_json, favoris_from_json


class TestFilm(unittest.TestCase):
    def test_creation_et_proprietes(self):
        f = Film("Matrix", "Wachowski", 1999, 8.7)
        self.assertEqual(f.titre, "Matrix")
        self.assertEqual(f.realisateur, "Wachowski")
        self.assertEqual(f.annee, 1999)
        self.assertEqual(f.note, 8.7)

    def test_immuabilite_et_slots(self):
        f = Film("Heat", "Michael Mann", 1995, 8.3)
        with self.assertRaises(FrozenInstanceError):
            f.note = 9.0
        with self.assertRaises((FrozenInstanceError, AttributeError)):
            f.nouvel_attribut = "test"

    def test_est_classique(self):
        avant_2000 = Film("Blade Runner", "Ridley Scott", 1982, 8.1)
        annee_2000 = Film("Gladiator", "Ridley Scott", 2000, 8.5)
        apres_2000 = Film("Dune", "Denis Villeneuve", 2021, 8.0)

        self.assertTrue(avant_2000.est_classique())
        self.assertFalse(annee_2000.est_classique())
        self.assertFalse(apres_2000.est_classique())

    def test_comparaison_par_note_croissante(self):
        faible = Film("Film A", "Réal A", 2015, 6.2)
        moyen = Film("Film B", "Réal B", 2018, 7.5)
        eleve = Film("Film C", "Réal C", 2022, 9.1)

        self.assertLess(faible, moyen)
        self.assertLess(moyen, eleve)
        tries = sorted([eleve, faible, moyen])
        self.assertEqual([f.titre for f in tries], ["Film A", "Film B", "Film C"])

    def test_to_json_et_from_json(self):
        original = Film("Parasite", "Bong Joon-ho", 2019, 8.5)
        texte_json = original.to_json()
        parsed = json.loads(texte_json)

        self.assertEqual(parsed["titre"], "Parasite")
        self.assertEqual(parsed["realisateur"], "Bong Joon-ho")
        self.assertEqual(parsed["annee"], 2019)
        self.assertEqual(parsed["note"], 8.5)

        reconstruit = Film.from_json(texte_json)
        self.assertEqual(reconstruit, original)

    def test_favoris_serialization_et_deserialization(self):
        liste = [
            Film("Alien", "Ridley Scott", 1979, 8.5),
            Film("Arrival", "Denis Villeneuve", 2016, 7.9),
        ]
        json_str = favoris_to_json(liste)
        recharges = favoris_from_json(json_str)
        self.assertEqual(recharges, liste)

    def test_cas_limites_valeurs_nulles_et_invalides(self):
        # Valeurs nulles ou vides
        with self.assertRaises(ValueError):
            Film("", "Réal", 2000, 7.0)
        with self.assertRaises(ValueError):
            Film("Titre", "   ", 2000, 7.0)
        with self.assertRaises(ValueError):
            Film.from_json("")

        # Notes hors bornes [0, 10]
        with self.assertRaises(ValueError):
            Film("Titre", "Réal", 2000, -0.1)
        with self.assertRaises(ValueError):
            Film("Titre", "Réal", 2000, 10.1)

        # Types invalides
        with self.assertRaises(TypeError):
            Film("Titre", "Réal", "2000", 7.0)
        with self.assertRaises(TypeError):
            Film("Titre", "Réal", 2000, "huit")
        with self.assertRaises(TypeError):
            Film("Titre", "Réal", True, 7.0)
        with self.assertRaises(TypeError):
            Film("Titre", "Réal", 2000, True)


if __name__ == "__main__":
    unittest.main()