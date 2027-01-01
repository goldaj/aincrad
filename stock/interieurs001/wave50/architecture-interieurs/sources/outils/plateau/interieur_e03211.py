"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03211'
SCENE='E03211'
ROW={'origin': 'E03211', 'entrance_id': '103211', 'model': 'Cite11', 'sx': '1.068333348', 'sy': '1.039386153', 'sz': '1.035344809', 'shell_width': '17.777066908', 'shell_depth': '10.601930844', 'ground_storey_height': '3.732435676', 'upper_storey_height': '3.232490937', 'storeys': '3', 'door_width': '2.414433366', 'door_height': '2.849996832', 'door_local_x': '0.000000000', 'threshold_x': '3505.697677383', 'threshold_z': '1977.759863281', 'outward_x': '-0.138136022', 'outward_z': '-0.990413267'}
PROFILE=['Maison des copistes de tissus', 'Maison des copistes de tissus', 'occupants partagent lettres et formes', 'maison_des_copistes_de_tissus', 'lettres', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:quillstand:loom']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
