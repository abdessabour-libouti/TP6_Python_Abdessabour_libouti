from dataclasses import dataclass, asdict, replace
import json


@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit: float) -> "Livre":
        """Retourne un nouveau Livre avec le prix réduit sans modifier l'instance actuelle."""
        if prix_reduit < 0:
            raise ValueError("Le prix réduit ne peut pas être négatif.")
        return replace(self, prix=float(prix_reduit))

    def __lt__(self, autre: object) -> bool:
        """Compare deux livres selon leur prix (ordre croissant)."""
        if not isinstance(autre, Livre):
            return NotImplemented
        return self.prix < autre.prix

    @classmethod
    def from_json(cls, chaine_json: str) -> "Livre":
        """Reconstruit un Livre à partir d'une chaîne JSON."""
        data = json.loads(chaine_json)
        return cls(
            titre=data["titre"],
            auteur=data["auteur"],
            annee=int(data["annee"]),
            prix=float(data["prix"]),
        )


def charger_livre_json(chaine_json: str) -> Livre:
    """Fonction utilitaire pour charger un Livre depuis une chaîne JSON."""
    return Livre.from_json(chaine_json)


if __name__ == "__main__":
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    json_str = livre.to_json()
    print(json_str)

    # Test promo() sans modifier l'original
    livre_promo = livre.promo(6.50)
    print("Original :", livre)
    print("En promo :", livre_promo)

    # Test chargement depuis JSON
    livre_reconstruit = charger_livre_json(json_str)
    print("Reconstruit :", livre_reconstruit)

    # Test comparaison et tri croissant selon le prix
    livres = [
        livre,
        livre_promo,
        Livre("Le Petit Prince", "Antoine de Saint-Exupéry", 1943, 12.50),
    ]
    print("Comparaison (6.50 < 9.90) :", livre_promo < livre)
    print("Tri croissant par prix :")
    for l in sorted(livres):
        print(f"  - {l.titre} ({l.prix:.2f} €)")