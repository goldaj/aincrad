"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02146'
SCENE='E02146'
ROW={'origin': 'E02146', 'entrance_id': '102146', 'model': 'Cite4', 'sx': '1.112777784', 'sy': '1.006994963', 'sz': '1.146551730', 'shell_width': '18.516622325', 'shell_depth': '11.740689712', 'ground_storey_height': '3.855783712', 'upper_storey_height': '3.131754334', 'storeys': '2', 'door_width': '2.514877792', 'door_height': '2.761180188', 'door_local_x': '0.000000000', 'threshold_x': '2683.528233948', 'threshold_z': '1777.141752625', 'outward_x': '-0.642520153', 'outward_z': '-0.766268786'}
PROFILE=['Salle des maquettes de ponts de jardin', 'Salle des maquettes de ponts de jardin', 'occupants partagent carte et herbier', 'salle_des_maquettes_de_ponts_de_jardin', 'carte', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:bridge:planter']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
