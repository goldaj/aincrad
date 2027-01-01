"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00555'
SCENE='E00555'
ROW={'origin': 'E00555', 'entrance_id': '100555', 'model': 'Cite0', 'sx': '1.253333303', 'sy': '0.961399853', 'sz': '1.142241388', 'shell_width': '20.855466167', 'shell_depth': '11.696551817', 'ground_storey_height': '3.681200038', 'upper_storey_height': '2.989953544', 'storeys': '2', 'door_width': '2.832533266', 'door_height': '2.636158398', 'door_local_x': '0.000000000', 'threshold_x': '2948.314800415', 'threshold_z': '1403.903660583', 'outward_x': '-0.595944627', 'outward_z': '-0.803025530'}
PROFILE=['Salle des collations de graveurs de reliefs', 'Salle des collations de graveurs de reliefs', 'occupants partagent effets et formes', 'salle_des_collations_de_graveurs_de_reliefs', 'effets', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:breadboard:tilemodel']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
