"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e02789'
SCENE='E02789'
ROW={'origin': 'E02789', 'entrance_id': '102789', 'model': 'Cite8', 'sx': '0.911111113', 'sy': '1.071294546', 'sz': '1.206034435', 'shell_width': '15.160888927', 'shell_depth': '12.349792618', 'ground_storey_height': '4.101986817', 'upper_storey_height': '3.331726038', 'storeys': '2', 'door_width': '2.059111116', 'door_height': '2.937489645', 'door_local_x': '0.000000000', 'threshold_x': '1564.437647400', 'threshold_z': '1894.402933350', 'outward_x': '-0.436016593', 'outward_z': '-0.899938626'}
PROFILE=['Maison des maquettes de ponts', 'Maison des maquettes de ponts', 'apprentis bâtisseurs étudient supports civils', 'ouvrages_civils', 'maquette', 'effets', 'plans', '6a5546', 'ac9674', '87697e', 'e5dcc9', '554437', 'pairedplinth:bridge:measure']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
