"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03352'
SCENE='E03352'
ROW={'origin': 'E03352', 'entrance_id': '103352', 'model': 'Cite4', 'sx': '0.795000011', 'sy': '1.068026304', 'sz': '0.941379331', 'shell_width': '13.228800179', 'shell_depth': '9.639724353', 'ground_storey_height': '4.089472719', 'upper_storey_height': '3.321561806', 'storeys': '2', 'door_width': '1.796700024', 'door_height': '2.928528126', 'door_local_x': '0.000000000', 'threshold_x': '936.437769775', 'threshold_z': '2015.006472778', 'outward_x': '0.597065267', 'outward_z': '0.802192662'}
PROFILE=['Atelier des mesures de consoles de salle de jeu', 'Atelier des mesures de consoles de salle de jeu', 'occupants partagent formes et jetons', 'atelier_des_mesures_de_consoles_de_salle_de_jeu', 'formes', 'effets', 'jetons', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:measure:top']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
