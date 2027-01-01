"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04510'
SCENE='E04510'
ROW={'origin': 'E04510', 'entrance_id': '104510', 'model': 'Cite8', 'sx': '1.016666658', 'sy': '1.007459998', 'sz': '1.104310327', 'shell_width': '16.917333194', 'shell_depth': '11.308137749', 'ground_storey_height': '3.857564333', 'upper_storey_height': '3.133200594', 'storeys': '2', 'door_width': '2.297666648', 'door_height': '2.762455315', 'door_local_x': '0.000000000', 'threshold_x': '4737.789501343', 'threshold_z': '2231.564371338', 'outward_x': '-0.484656969', 'outward_z': '-0.874704306'}
PROFILE=['Maison des gardes de tissus de fête de printemps', 'Maison des gardes de tissus de fête de printemps', 'occupants partagent formes et herbier', 'maison_des_gardes_de_tissus_de_fête_de_printemps', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:loom:planter']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
