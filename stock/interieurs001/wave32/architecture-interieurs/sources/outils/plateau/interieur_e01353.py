"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01353'
SCENE='E01353'
ROW={'origin': 'E01353', 'entrance_id': '101353', 'model': 'Cite1', 'sx': '1.229444460', 'sy': '1.079294562', 'sz': '0.904310343', 'shell_width': '20.457955820', 'shell_depth': '9.260137912', 'ground_storey_height': '4.033323779', 'upper_storey_height': '3.356606089', 'storeys': '3', 'door_width': '2.778544480', 'door_height': '2.959425690', 'door_local_x': '0.000000000', 'threshold_x': '2617.254408722', 'threshold_z': '1626.374387207', 'outward_x': '0.294707524', 'outward_z': '0.955587503'}
PROFILE=['Atelier des petites pesées de couleurs', 'Atelier des petites pesées de couleurs', 'occupants partagent graphique et formes', 'atelier_des_petites_pesées_de_couleurs', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:scale:tilemodel']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
