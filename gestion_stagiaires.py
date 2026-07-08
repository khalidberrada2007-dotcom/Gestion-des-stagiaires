        ###  GESTION DES STAGIAIRES  ###
import json
import os
from datetime import datetime

FICHIER_STG = "stagiaires.json"

def charger(fichier):
    if os.path.exists(fichier):
        with open(fichier, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def sauvegarder(donnees, fichier):
    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(donnees, f, indent=4, ensure_ascii=False)

class Personne:
    def __init__(self, nom, prenom, matricule):
        self._nom = nom
        self._prenom = prenom
        self._matricule = matricule
    
    def __str__(self):
        return f"[{self._matricule}] {self._nom} {self._prenom}"

class Stagiaire(Personne):
    def __init__(self, nom, prenom, matricule, niveau, filiere, groupe):
        super().__init__(nom, prenom, matricule)
        self._niveau = niveau
        self._filiere = filiere
        self._groupe = groupe
        self._date_inscription = datetime.now().strftime("%d/%m/%Y")
        self._absences = 0
    
    def __str__(self):
        return f"{super().__str__()} | {self._filiere} | {self._niveau} | Grp: {self._groupe} | Abs: {self._absences}"

    def to_dict(self):
        return self.__dict__

class GestionStagiaire:
    def __init__(self):
        data = charger(FICHIER_STG)
        self.liste_stg = []
        for s in data:
            stg = Stagiaire(s['_nom'], s['_prenom'], s['_matricule'], s['_niveau'], s['_filiere'], s['_groupe'])
            stg._absences = s['_absences'] # bach mayt3awdch l abs mn 0
            self.liste_stg.append(stg)
    
    def AjouterStg(self, stg):
        if not any(s._matricule == stg._matricule for s in self.liste_stg):
            self.liste_stg.append(stg)
            self.sauvegarde()
            print("✓ Stagiaire ajouté")
        else: print("✗ Matricule déjà existant")

    def ChercherStg(self, mot_cle):
        resultats = [s for s in self.liste_stg if mot_cle.lower() in s._nom.lower() or mot_cle.lower() in s._matricule.lower() or mot_cle.lower() in s._filiere.lower()]
        self.ListerStg(resultats)

    def ListerStg(self, liste=None):
        if liste is None: liste = self.liste_stg
        if not liste: print("Aucun stagiaire")
        else:
            print(f"\n{'Matricule':<10} {'Nom':<15} {'Prenom':<15} {'Filiere':<10} {'Niveau':<12} {'Groupe':<8} {'Abs'}")
            print("-"*80)
            for s in liste: 
                print(f"{s._matricule:<10} {s._nom:<15} {s._prenom:<15} {s._filiere:<10} {s._niveau:<12} {s._groupe:<8} {s._absences}")

    def SupprimerStg(self, matSup):
        stg = next((s for s in self.liste_stg if s._matricule == matSup), None)
        if stg:
            self.liste_stg.remove(stg)
            self.sauvegarde()
            print("✓ Stagiaire supprimé")
        else: print("✗ Matricule non trouvé")

    def ModifierStg(self, matModf):
        stg = next((s for s in self.liste_stg if s._matricule == matModf), None)
        if stg:
            print("Laisser vide pour ne pas modifier")
            nv_nom = input(f"Nouveau Nom [{stg._nom}]: ") or stg._nom
            nv_prenom = input(f"Nouveau Prénom [{stg._prenom}]: ") or stg._prenom
            nv_filiere = input(f"Nouvelle Filière [{stg._filiere}]: ") or stg._filiere
            nv_groupe = input(f"Nouveau Groupe [{stg._groupe}]: ") or stg._groupe
            stg._nom, stg._prenom, stg._filiere, stg._groupe = nv_nom, nv_prenom, nv_filiere, nv_groupe
            self.sauvegarde()
            print("✓ Modifié")
        else: print("✗ Matricule non trouvé")

    def AjouterAbsence(self, mat):
        stg = next((s for s in self.liste_stg if s._matricule == mat), None)
        if stg:
            stg._absences += 1
            self.sauvegarde()
            print(f"✓ Absence ajoutée. Total: {stg._absences}")
        else: print("✗ Matricule non trouvé")

    def TrierStg(self, critere="nom"):
        if critere == "nom": self.liste_stg.sort(key=lambda x: x._nom)
        elif critere == "filiere": self.liste_stg.sort(key=lambda x: x._filiere)
        elif critere == "groupe": self.liste_stg.sort(key=lambda x: x._groupe)
        print(f"✓ Trié par {critere}")

    def Statistiques(self):
        print(f"\n--- STATISTIQUES OFPPT ---")
        print(f"Total Stagiaires: {len(self.liste_stg)}")
        filieres = {}
        for s in self.liste_stg:
            filieres[s._filiere] = filieres.get(s._filiere, 0) + 1
        for f, n in filieres.items():
            print(f"{f}: {n} stagiaires")

    def ExporterCSV(self):
        with open("export_stagiaires.csv", "w", encoding="utf-8") as f:
            f.write("Matricule,Nom,Prenom,Niveau,Filiere,Groupe,Absences,Date\n")
            for s in self.liste_stg:
                f.write(f"{s._matricule},{s._nom},{s._prenom},{s._niveau},{s._filiere},{s._groupe},{s._absences},{s._date_inscription}\n")
        print("✓ Exporté dans export_stagiaires.csv")

    def sauvegarde(self):
        sauvegarder([s.to_dict() for s in self.liste_stg], FICHIER_STG)

def menu():
    gestion = GestionStagiaire()
    while True:
        print("\n========== GESTION STAGIAIRES OFPPT ==========")
        choix = input("1.Ajouter \n2.Recher \n3.Lister \n4.Supprimer \n5.Modifier \n6.Absence \n7.Trier \n8.Stats \n9.Export \n10.Quitter\nChoix: ")

        match choix:
            case "1":
                gestion.AjouterStg(Stagiaire(
                    input("Nom: "), input("Prénom: "), input("Matricule: "),
                    input("Niveau: "), input("Filière: "), input("Groupe: ")
                ))
            case "2": gestion.ChercherStg(input("Recher: "))
            case "3": gestion.ListerStg()
            case "4": gestion.SupprimerStg(input("Matricule à supprimer: "))
            case "5": gestion.ModifierStg(input("Matricule à modifier: "))
            case "6": gestion.AjouterAbsence(input("Matricule: "))
            case "7":
                crit = input("Trier par: 1.Nom 2.Filière 3.Groupe: ")
                gestion.TrierStg("nom" if crit=="1" else "filiere" if crit=="2" else "groupe")
            case "8": gestion.Statistiques()
            case "9": gestion.ExporterCSV()
            case "10": print("Au revoir !"); break
            case _: print("Choix invalide!")

menu()