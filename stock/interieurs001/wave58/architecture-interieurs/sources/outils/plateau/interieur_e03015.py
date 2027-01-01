"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03015'
SCENE='E03015'
ROW={'origin': 'E03015', 'entrance_id': '103015', 'model': 'Cite0', 'sx': '0.943888870', 'sy': '0.962630868', 'sz': '0.914655163', 'shell_width': '15.706310801', 'shell_depth': '9.366068867', 'ground_storey_height': '3.685913593', 'upper_storey_height': '2.993781999', 'storeys': '2', 'door_width': '2.133188847', 'door_height': '2.639533840', 'door_local_x': '0.000000000', 'threshold_x': '4291.855596161', 'threshold_z': '1947.098265381', 'outward_x': '-0.312666516', 'outward_z': '0.949862964'}
PROFILE=['Atelier des navettes à motif de fleurs', 'Atelier des navettes à motif de fleurs', 'occupants partagent formes et herbier', 'atelier_des_navettes_à_motif_de_fleurs', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:shuttle:herbariumopen']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
