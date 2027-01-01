"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04775'
SCENE='E04775'
ROW={'origin': 'E04775', 'entrance_id': '104775', 'model': 'Cite4', 'sx': '1.233333335', 'sy': '0.990454555', 'sz': '1.247413756', 'shell_width': '20.522666691', 'shell_depth': '12.773516857', 'ground_storey_height': '3.792450489', 'upper_storey_height': '3.080313665', 'storeys': '2', 'door_width': '2.787333337', 'door_height': '2.715826389', 'door_local_x': '0.000000000', 'threshold_x': '4482.610028381', 'threshold_z': '2283.868035889', 'outward_x': '0.508891166', 'outward_z': '0.860830867'}
PROFILE=["Maison des nettoyeurs de fioles d'atelier", "Maison des nettoyeurs de fioles d'atelier", 'occupants partagent formes et lettres', "maison_des_nettoyeurs_de_fioles_d'atelier", 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:duster:bottle']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
