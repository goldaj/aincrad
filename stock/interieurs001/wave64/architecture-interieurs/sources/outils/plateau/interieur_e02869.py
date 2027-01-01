"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02869'
SCENE='E02869'
ROW={'origin': 'E02869', 'entrance_id': '102869', 'model': 'Cite8', 'sx': '0.963333325', 'sy': '1.079994917', 'sz': '0.981034456', 'shell_width': '16.029866525', 'shell_depth': '10.045792830', 'ground_storey_height': '4.135300537', 'upper_storey_height': '3.358784192', 'storeys': '2', 'door_width': '2.177133314', 'door_height': '2.961346062', 'door_local_x': '0.000000000', 'threshold_x': '1184.492190495', 'threshold_z': '1910.797383118', 'outward_x': '-0.011518918', 'outward_z': '-0.999933655'}
PROFILE=['Salle des maquettes de ponts de jardin de printemps', 'Salle des maquettes de ponts de jardin de printemps', 'occupants partagent carte et herbier', 'salle_des_maquettes_de_ponts_de_jardin_de_printemps', 'carte', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:bridge:planter']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
