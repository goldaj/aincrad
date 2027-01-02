"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04497'
SCENE='E04497'
ROW={'origin': 'E04497', 'entrance_id': '104497', 'model': 'Cite9', 'sx': '0.799444438', 'sy': '1.089289546', 'sz': '1.200000031', 'shell_width': '13.302755447', 'shell_depth': '12.288000314', 'ground_storey_height': '4.070675033', 'upper_storey_height': '3.387690488', 'storeys': '3', 'door_width': '1.806744430', 'door_height': '2.986831935', 'door_local_x': '0.000000000', 'threshold_x': '1655.244150696', 'threshold_z': '2240.210103149', 'outward_x': '0.278991101', 'outward_z': '0.960293687'}
PROFILE=['Salle des modèles de ponts à jeu de table', 'Salle des modèles de ponts à jeu de table', 'occupants partagent carte et jetons', 'salle_des_modèles_de_ponts_à_jeu_de_table', 'carte', 'effets', 'jetons', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:bridge:gameboard']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
