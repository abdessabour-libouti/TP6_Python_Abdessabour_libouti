from dataclasses import dataclass, asdict
import json


@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self) -> None:
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre du film est obligatoire.")
        if not isinstance(self.realisateur, str) or not self.realisateur.strip():
            raise ValueError("Le réalisateur du film est obligatoire.")
        if isinstance(self.annee, bool) or not isinstance(self.annee, int):
            raise TypeError("L'année doit être un entier.")
        if isinstance(self.note, bool) or not isinstance(self.note, (int, float)):
            raise TypeError("La note doit être un nombre.")

        note_float = float(self.note)
        if not (0.0 <= note_float <= 10.0):
            raise ValueError("La note doit être comprise entre 0 et 10.")

        # Normalisation des types en conservant l'immuabilité via object.__setattr__
        object.__setattr__(self, "titre", self.titre.strip())
        object.__setattr__(self, "realisateur", self.realisateur.strip())
        object.__setattr__(self, "note", note_float)

    def est_classique(self) -> bool:
        """Retourne True si le film est sorti avant l'an 2000."""
        return self.annee < 2000

    def to_json(self) -> str:
        """Renvoie la représentation JSON complète du film."""
        return json.dumps(asdict(self), ensure_ascii=False)

    def __lt__(self, autre: object) -> bool:
        """Compare deux films par note croissante (ordre naturel)."""
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note < autre.note

    @classmethod
    def from_json(cls, chaine_json: str) -> "Film":
        """Reconstruit une instance de Film à partir d'une chaîne JSON."""
        if not isinstance(chaine_json, str) or not chaine_json.strip():
            raise ValueError("La chaîne JSON ne peut pas être vide.")

        data = json.loads(chaine_json)
        if not isinstance(data, dict):
            raise ValueError("Le JSON doit représenter un objet.")

        champs_requis = {"titre", "realisateur", "annee", "note"}
        if not champs_requis.issubset(data.keys()):
            manquants = sorted(champs_requis - set(data.keys()))
            raise ValueError(f"Champs manquants dans le JSON : {', '.join(manquants)}.")

        return cls(
            titre=data["titre"],
            realisateur=data["realisateur"],
            annee=data["annee"],
            note=data["note"],
        )


def favoris_to_json(favoris: list[Film]) -> str:
    """Sérialise une liste de films favoris en chaîne JSON."""
    if not isinstance(favoris, list) or not all(isinstance(f, Film) for f in favoris):
        raise TypeError("favoris doit être une liste d'instances Film.")
    return json.dumps([asdict(f) for f in favoris], ensure_ascii=False)


def favoris_from_json(chaine_json: str) -> list[Film]:
    """Reconstruit une liste de Film depuis une chaîne JSON."""
    if not isinstance(chaine_json, str) or not chaine_json.strip():
        raise ValueError("La chaîne JSON ne peut pas être vide.")

    data = json.loads(chaine_json)
    if not isinstance(data, list):
        raise ValueError("Le JSON doit représenter une liste de films.")

    return [
        Film(
            titre=item["titre"],
            realisateur=item["realisateur"],
            annee=item["annee"],
            note=item["note"],
        )
        for item in data
    ]


if __name__ == "__main__":
    f1 = Film("Inception", "Christopher Nolan", 2010, 8.8)
    f2 = Film("Pulp Fiction", "Quentin Tarantino", 1994, 8.9)
    f3 = Film("Le Fabuleux Destin d'Amélie Poulain", "Jean-Pierre Jeunet", 2001, 8.3)

    print("JSON f1 :", f1.to_json())
    print("f1 classique (< 2000) :", f1.est_classique())
    print("f2 classique (< 2000) :", f2.est_classique())

    favoris = [f1, f2, f3]
    print("\nTri par note croissante :")
    for film in sorted(favoris):
        print(f"  - {film.titre} ({film.note}/10)")

    json_favoris = favoris_to_json(favoris)
    print("\nFavoris JSON :", json_favoris)
    print("Favoris rechargés :", favoris_from_json(json_favoris))