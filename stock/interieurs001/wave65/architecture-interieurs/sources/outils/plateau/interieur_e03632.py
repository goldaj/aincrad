"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03632'
SCENE='E03632'
ROW={'origin': 'E03632', 'entrance_id': '103632', 'model': 'Cite9', 'sx': '0.772777801', 'sy': '0.954860032', 'sz': '1.267241384', 'shell_width': '12.859022617', 'shell_depth': '12.976551769', 'ground_storey_height': '3.568311938', 'upper_storey_height': '2.969614698', 'storeys': '3', 'door_width': '1.746477831', 'door_height': '2.618226207', 'door_local_x': '0.000000000', 'threshold_x': '3975.928929291', 'threshold_z': '2070.030053101', 'outward_x': '0.212518780', 'outward_z': '-0.977156982'}
PROFILE=['Maison des gardes de tissus de fête de jardin nocturne', 'Maison des gardes de tissus de fête de jardin nocturne', 'occupants partagent formes et herbier', 'maison_des_gardes_de_tissus_de_fête_de_jardin_nocturne', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:loom:planter']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
