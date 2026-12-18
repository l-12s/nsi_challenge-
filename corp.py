from tkinter import *
from tkinter.messagebox import *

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

## Création du bouton, avec le texte, la taille, la fonction exécutée SANS PARAMETRE !
mon_bouton = Button(graphique, text = "Validation", width = 15, height = 2, command = clic_bouton) # création
graphique.create_window(200, 300, window = mon_bouton) # on place le bouton sur le canevas

## Création d'un champ d'entrée, comme un formulaire
mon_champ = Entry(graphique) # création
graphique.create_window(200, 200, window = mon_champ) # on place le champ sur le canevas

## Affichage d'une image sur le canevas. L'image doit être au même endroit que le fichier python
mouton = PhotoImage(file = "mouton.png", master = root) # création
mouton = mouton.subsample(6, 6) # Divise la largeur et la hauteur par 3
graphique.create_image(500, 600, image = mouton) # on place l'image sur le canevas
graphique.create_image(1000, 600, image = mouton) # on place l'image sur le canevas

vache = PhotoImage(file = "vache.png", master = root) # création
vache = vache.subsample(6, 6) # Divise la largeur et la hauteur par 3
graphique.create_image(500, 300, image = vache) # on place l'image sur le canevas
graphique.create_image(1000, 300, image = vache) # on place l'image sur le canevas


## Affichage de texte sur le canevas. Statique (non affecté) ou dynamique (affecté)
graphique.create_text(200, 100, text = "Je me rappelle de :") # statique
reponse = graphique.create_text(200, 130, text = "", justify = "center", fill = "red") # dynamique





def verif(select1, select2):
    if select1 == select2:
        ... #faire retourner les deux cartes
    else:
        ... #les passer en rouge une sec










root.mainloop() # boucle obligatoire pour exécuter le module tkinter.
                # doit être la dernière ligne du code !