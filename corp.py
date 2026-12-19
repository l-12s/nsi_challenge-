from tkinter import *
from tkinter.messagebox import *
from random import randint



def alea():
    choix = ["mouton", "mouton", "vache", "vache"]
    hasard = randint(0, len(choix) - 1)
    emplacement1 = choix[hasard]
    choix.remove(emplacement1)

    hasard = randint(0, len(choix) - 1)
    emplacement2 = choix[hasard]
    choix.remove(emplacement2)

    hasard = randint(0, len(choix) - 1)
    emplacement3 = choix[hasard]
    choix.remove(emplacement3)

    hasard = randint(0, len(choix) - 1)
    emplacement4 = choix[hasard]
    choix.remove(emplacement4)
    return (emplacement1, emplacement2, emplacement3, emplacement4)


root = Tk() # initialisation du module tkinter

taille = (root.winfo_screenwidth(), root.winfo_screenheight()) # récupère la taille de l'écran (inutile)
root.geometry(f"+{int(taille[0] * 0.0)}+{int(taille[1] * 0.0)}") # placement du coin supérieur gauche
root.title("memo") # titre de la fenêtre

## Il faut à présent un canevas pour pouvoir créer, dessiner ...
graphique = Canvas(root, width = taille[0] * 1, height = taille[1] * 1, bg = "black") # création
graphique.pack() # affichage du canevas

def clic_bouton():
    """ Récupère la valeur entrée dans 'mon_champ', Affiche un message pop-up avec cette valeur,
        Affiche la valeur dans le texte 'reponse', Efface la valeur entrée dans 'mon_champ'
        Entrée : aucune.
        Sortie : aucune. """
    valeur = mon_champ.get() # on récupère la valeur entrée
    showinfo("Ce que vous avez rentrez :", f'La chaîne entrée est "{valeur}"') # message pop-up
    graphique.itemconfigure(reponse, text = valeur) # modification du texte affiché
    mon_champ.delete(0, len(valeur)) # on vide le champ d'entrée
    return None # inutile, mais c'est toujours mieux de le savoir

def clic_bouton1():
    """ Récupère la valeur entrée dans 'mon_champ', Affiche un message pop-up avec cette valeur,
        Affiche la valeur dans le texte 'reponse', Efface la valeur entrée dans 'mon_champ'
        Entrée : aucune.
        Sortie : aucune. """
    if cache1["bg"] == "white":
        cache1.config(bg="grey")
    else:
        cache1.config(bg="white")
    return None # inutile, mais c'est toujours mieux de le savoir

def clic_bouton2():
    """ Récupère la valeur entrée dans 'mon_champ', Affiche un message pop-up avec cette valeur,
        Affiche la valeur dans le texte 'reponse', Efface la valeur entrée dans 'mon_champ'
        Entrée : aucune.
        Sortie : aucune. """
    if cache2["bg"] == "white":
        cache2.config(bg="grey")
    else:
        cache2.config(bg="white")
    return None # inutile, mais c'est toujours mieux de le savoir

def clic_bouton3():
    """ Récupère la valeur entrée dans 'mon_champ', Affiche un message pop-up avec cette valeur,
        Affiche la valeur dans le texte 'reponse', Efface la valeur entrée dans 'mon_champ'
        Entrée : aucune.
        Sortie : aucune. """
    if cache3["bg"] == "white":
        cache3.config(bg="grey")
    else:
        cache3.config(bg="white")
    return None # inutile, mais c'est toujours mieux de le savoir

def clic_bouton4():
    """ Récupère la valeur entrée dans 'mon_champ', Affiche un message pop-up avec cette valeur,
        Affiche la valeur dans le texte 'reponse', Efface la valeur entrée dans 'mon_champ'
        Entrée : aucune.
        Sortie : aucune. """
    if cache4["bg"] == "white":
        cache4.config(bg="grey")
    else:
        cache4.config(bg="white")
    return None # inutile, mais c'est toujours mieux de le savoir

## Création du bouton, avec le texte, la taille, la fonction exécutée SANS PARAMETRE !
cache1 = Button(graphique, text = "image 1", width = 50, height = 15,bg="white", command = clic_bouton1) # création
graphique.create_window(500, 300, window = cache1) # on place le bouton sur le canevas

cache2 = Button(graphique, text = "image 2", width = 50, height = 15, bg="white", command = clic_bouton2) # création
graphique.create_window(1000, 300, window = cache2) # on place le bouton sur le canevas

cache3 = Button(graphique, text = "image 2", width = 50, height = 15, bg="white", command = clic_bouton3) # création
graphique.create_window(500, 600, window = cache3) # on place le bouton sur le canevas

cache4 = Button(graphique, text = "image 2", width = 50, height = 15, bg="white", command = clic_bouton4) # création
graphique.create_window(1000, 600, window = cache4) # on place le bouton sur le canevas

#### Création d'un champ d'entrée, comme un formulaire
##mon_champ = Entry(graphique) # création
##graphique.create_window(200, 200, window = mon_champ) # on place le champ sur le canevas

## Affichage d'une image sur le canevas. L'image doit être au même endroit que le fichier python
img_mouton = PhotoImage(file = "mouton.png", master = root) # création
img_mouton = img_mouton.subsample(6, 6) # Divise la largeur et la hauteur par 3
img_vache = PhotoImage(file = "vache.png", master = root) # création
img_vache = img_vache.subsample(6, 6) # Divise la largeur et la hauteur par 3
imagess = {
    "mouton": img_mouton,
    "vache": img_vache
}
images = alea()
graphique.create_image(500, 300, image = imagess[images[0]]) # on place l'image sur le canevas
graphique.create_image(1000, 300, image = imagess[images[1]]) # on place l'image sur le canevas
graphique.create_image(500, 600, image = imagess[images[2]]) # on place l'image sur le canevas
graphique.create_image(1000, 600, image = imagess[images[3]]) # on place l'image sur le canevas

## Affichage de texte sur le canevas. Statique (non affecté) ou dynamique (affecté)
graphique.create_text(200, 100, text = "cliquer sur vous immages :") # statique
reponse = graphique.create_text(200, 130, text = "", justify = "center", fill = "red") # dynamique





def verif(select1, select2):
    if select1 == select2:
        ... #faire retourner les deux cartes
    else:
        ... #les passer en rouge une sec












root.mainloop() # boucle obligatoire pour exécuter le module tkinter.
                # doit être la dernière ligne du code !