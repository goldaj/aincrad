"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01605'
SCENE='E01605'
ROW={'origin': 'E01605', 'entrance_id': '101605', 'model': 'Cite4', 'sx': '0.973333355', 'sy': '1.054372191', 'sz': '0.981034490', 'shell_width': '16.196267024', 'shell_depth': '10.045793178', 'ground_storey_height': '4.037191121', 'upper_storey_height': '3.279097515', 'storeys': '2', 'door_width': '2.199733382', 'door_height': '2.891088549', 'door_local_x': '0.000000000', 'threshold_x': '1759.247036133', 'threshold_z': '1679.976596985', 'outward_x': '0.461284092', 'outward_z': '0.887252493'}
PROFILE=['Atelier des carreaux de salles de danse de jardin', 'Atelier des carreaux de salles de danse de jardin', 'occupants partagent graphique et herbier', 'atelier_des_carreaux_de_salles_de_danse_de_jardin', 'graphique', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:tilemodel:planter']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
