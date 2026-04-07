#Initialisation
from psychopy import visual, core, event, gui
import pandas as pd
import random
import time, sys, os

# Créer une fenêtre virtuelle
w = visual.Window(size=[800,600],color="black",units='deg', monitor='testMonitor')

#Création des objets 
cross = visual.TextStim(w, text = 'x', color = "white", height = 30)
isi = visual.Rect(w, size=[300,200], fillColor="white", lineColor="white")
consigne = visual.TextStim(w,text = "A l'aide des flêches gauche et droite de votre clavier, Précisez si le baton pend à gauche ou à droite")
pause = visual.TextStim(w, text = "Petite pause ! Appuyer sur la barre espace pour poursuivre.", color = "white")
rod = visual.Line(w, start=(0, -2), end=(0, 2), lineWidth=0.2, lineColor='white')
rod_angles = [-7,-4,-2,-1,0,1,2,4,7]



#Tâche
for i in range (10):
    rod.ori = random.choice(rod_angles)
    rod.draw()
    w.flip()
    core.wait(0.5)

