class Employe:
    def __init__(self, numero_permis, nom, prenom):
        self.numero_permis = numero_permis
        self.nom = nom
        self.prenom = prenom
        self.voiture_service = None
    def afficher_informations(self):
      print(f"Employ : self.prenom self.nom")
      print(f"Numro de permis : self.numero_permis")
      if self.voiture_service is not None:
          print("Voiture de service attribue :")
          print(f"  Matricule : self.voiture_service.matricule")
          print(f"  Marque : self.voiture_service.marque")
          print(f"  Anne : self.voiture_service.annee")
          print(f"  Kilomtrage : self.voiture_service.kilometrage")
      else:
          print("Aucune voiture de service attribue.")

          def affecter_voiture(self, voiture):
              if self.voiture_service is not None:
                  print(f"Impossible : self.prenom self.nom possde dj une voiture.")
                  return

              if voiture.chauffeur is not None:
                      print(f"Impossible : la voiture voiture.matricule est dj attribue  "f"voiture.chauffeur.prenom voiture.chauffeur.nom.")
                      return

              self.voiture_service = voiture
              voiture.chauffeur = self
              print(f"Voiture voiture.matricule affecte  self.prenom self.nom.")

          def retirer_voiture(self):
             if self.voiture_service is None:
                print(f"self.prenom self.nom n'a aucune voiture  retirer.")
                return
             matricule = self.voiture_service.matricule
             self.voiture_service.chauffeur = None
             self.voiture_service = None
             print(f"Voiture {matricule} retirée de {self.prenom} {self.nom}.")
class Voiture:
    def __init__(self, matricule, annee, marque, kilometrage):
        self.matricule = matricule
        self.annee = annee
        self.marque = marque
        self.kilometrage = kilometrage
        self.chauffeur = None

def afficher_informations(self):
    print(f"Voiture : {self.marque}")
    print(f"Matricule : {self.matricule}")
    print(f"Année : {self.annee}")
    print(f"Kilométrage : {self.kilometrage}")
    if self.chauffeur is not None:
        print("Chauffeur attribué :")
        print(f"  Nom : {self.chauffeur.prenom} {self.chauffeur.nom}")
        print(f"  Numéro de permis : {self.chauffeur.numero_permis}")
    else:
        print("Aucun chauffeur attribué.")
def main():
    e1 = Employe("P001", "Dupont", "Jean")
    e2 = Employe("P002", "Martin", "Sophie")
    e3 = Employe("P003", "Bernard", "Ali")

    v1 = Voiture("AA-123-BB", 2020, "Peugeot", 45000)
    v2 = Voiture("CC-456-DD", 2021, "Renault", 30000)
    v3 = Voiture("EE-789-FF", 2019, "Toyota", 60000)
    print("Affichage initial des employés")
    e1.afficher_informations()
    e2.afficher_informations()
    e3.afficher_informations()

    print("Affichage initial des voitures")
    v1.afficher_informations()
    v2.afficher_informations()
    v3.afficher_informations()
    print(" Affectation de voitures")
    e1.affecter_voiture(v1)
    e2.affecter_voiture(v2)

    print("Affichage après affectation")
    e1.afficher_informations()
    e2.afficher_informations()
    v1.afficher_informations()
    v2.afficher_informations()
    print("Retrait de voiture")
    e1.retirer_voiture()
    print("Affichage après retrait")
    e1.afficher_informations()
    v1.afficher_informations()
    print("Tentative d'affectation interdite")
    e3.affecter_voiture(v2)