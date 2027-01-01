"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04614'
SCENE='E04614'
ROW={'origin': 'E04614', 'entrance_id': '104614', 'model': 'Cite4', 'sx': '1.315000003', 'sy': '1.066137671', 'sz': '1.082758593', 'shell_width': '21.881600049', 'shell_depth': '11.087447991', 'ground_storey_height': '4.082241144', 'upper_storey_height': '3.315688158', 'storeys': '2', 'door_width': '2.971900007', 'door_height': '2.923349495', 'door_local_x': '0.000000000', 'threshold_x': '2738.835359192', 'threshold_z': '2256.904493713', 'outward_x': '0.614285196', 'outward_z': '0.789084088'}
PROFILE=['Atelier des cadres de rangement', 'Atelier des cadres de rangement', 'occupants partagent formes et graphique', 'atelier_des_cadres_de_rangement', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:moulding:memorybox']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
