class Employee:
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
