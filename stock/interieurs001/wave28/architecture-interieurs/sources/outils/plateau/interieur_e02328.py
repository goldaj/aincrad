"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02328'
SCENE='E02328'
ROW={'origin': 'E02328', 'entrance_id': '102328', 'model': 'Cite9', 'sx': '0.961111126', 'sy': '1.069387078', 'sz': '0.976724131', 'shell_width': '15.992889129', 'shell_depth': '10.001655105', 'ground_storey_height': '3.996299512', 'upper_storey_height': '3.325793813', 'storeys': '3', 'door_width': '2.172111144', 'door_height': '2.932259369', 'door_local_x': '0.000000000', 'threshold_x': '2875.745223160', 'threshold_z': '1810.046767273', 'outward_x': '-0.054950179', 'outward_z': '-0.998489098'}
PROFILE=['Maison des poteries de cuisine', 'Maison des poteries de cuisine', 'occupants partagent tasses et graphique', 'maison_des_poteries_de_cuisine', 'tasses', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:bottle:tilemodel']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
