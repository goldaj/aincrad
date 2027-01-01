"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02001'
SCENE='E02001'
ROW={'origin': 'E02001', 'entrance_id': '102001', 'model': 'Cite5', 'sx': '0.796111112', 'sy': '1.118880630', 'sz': '1.010344818', 'shell_width': '13.247288908', 'shell_depth': '10.345930941', 'ground_storey_height': '4.181256913', 'upper_storey_height': '3.479718758', 'storeys': '3', 'door_width': '1.799211114', 'door_height': '3.067970686', 'door_local_x': '0.000000000', 'threshold_x': '3847.185717316', 'threshold_z': '1759.529845581', 'outward_x': '-0.426095125', 'outward_z': '0.904678365'}
PROFILE=['Cercle des modèles de ponts piétons', 'Cercle des modèles de ponts piétons', 'occupants partagent maquette et plans', 'cercle_des_modèles_de_ponts_piétons', 'maquette', 'effets', 'plans', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:bridge:routeboard']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
