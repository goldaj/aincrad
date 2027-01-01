"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00544'
SCENE='E00544'
ROW={'origin': 'E00544', 'entrance_id': '100544', 'model': 'Cite7', 'sx': '0.829444426', 'sy': '1.115370154', 'sz': '1.231034434', 'shell_width': '13.801955254', 'shell_depth': '12.605792609', 'ground_storey_height': '4.005294224', 'upper_storey_height': '3.468801180', 'storeys': '3', 'door_width': '1.874544404', 'door_height': '3.058344963', 'door_local_x': '0.000000000', 'threshold_x': '2026.324717979', 'threshold_z': '1412.720581665', 'outward_x': '0.062616333', 'outward_z': '0.998037672'}
PROFILE=["Salle des jeux de jetons d'argile", "Salle des jeux de jetons d'argile", 'occupants partagent jetons et graphique', "salle_des_jeux_de_jetons_d'argile", 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:gameboard:tilemodel']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
