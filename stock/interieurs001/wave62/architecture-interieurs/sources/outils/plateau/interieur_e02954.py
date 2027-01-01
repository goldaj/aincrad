"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02954'
SCENE='E02954'
ROW={'origin': 'E02954', 'entrance_id': '102954', 'model': 'Cite3', 'sx': '1.283888886', 'sy': '1.055181265', 'sz': '0.852586209', 'shell_width': '21.363911061', 'shell_depth': '8.730482785', 'ground_storey_height': '3.789155922', 'upper_storey_height': '3.281613734', 'storeys': '3', 'door_width': '2.901588882', 'door_height': '2.893307028', 'door_local_x': '0.000000000', 'threshold_x': '2355.338186646', 'threshold_z': '1934.607951050', 'outward_x': '-0.566262398', 'outward_z': '0.824225028'}
PROFILE=['Atelier des navettes à motif de feuilles', 'Atelier des navettes à motif de feuilles', 'occupants partagent formes et herbier', 'atelier_des_navettes_à_motif_de_feuilles', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:shuttle:herbariumopen']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
