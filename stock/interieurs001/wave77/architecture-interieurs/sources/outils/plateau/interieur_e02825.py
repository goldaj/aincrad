"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02825'
SCENE='E02825'
ROW={'origin': 'E02825', 'entrance_id': '102825', 'model': 'Cite11', 'sx': '1.217222196', 'sy': '1.032610178', 'sz': '1.193103418', 'shell_width': '20.254577341', 'shell_depth': '12.217379005', 'ground_storey_height': '3.708103149', 'upper_storey_height': '3.211417654', 'storeys': '3', 'door_width': '2.750922163', 'door_height': '2.831417108', 'door_local_x': '0.000000000', 'threshold_x': '2246.832597351', 'threshold_z': '1901.876692505', 'outward_x': '0.557020565', 'outward_z': '-0.830498700'}
PROFILE=['Bureau des copistes des ornements de seuil', 'Bureau des copistes des ornements de seuil', 'occupants partagent lettres et formes', 'bureau_des_copistes_des_ornements_de_seuil', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:quillstand:modelarch']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
