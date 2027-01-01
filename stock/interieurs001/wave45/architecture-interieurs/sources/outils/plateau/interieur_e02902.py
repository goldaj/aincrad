"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02902'
SCENE='E02902'
ROW={'origin': 'E02902', 'entrance_id': '102902', 'model': 'Cite10', 'sx': '1.282777794', 'sy': '0.961117923', 'sz': '1.259482758', 'shell_width': '21.345422485', 'shell_depth': '12.897103441', 'ground_storey_height': '3.874266349', 'upper_storey_height': '2.989076741', 'storeys': '2', 'door_width': '2.899077814', 'door_height': '2.635385346', 'door_local_x': '0.000000000', 'threshold_x': '1473.172991028', 'threshold_z': '1925.848549500', 'outward_x': '-0.653948942', 'outward_z': '0.756538685'}
PROFILE=['Salle des essais de jeu de plateau', 'Salle des essais de jeu de plateau', 'occupants partagent jetons et graphique', 'salle_des_essais_de_jeu_de_plateau', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:gameboard:quillstand']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
