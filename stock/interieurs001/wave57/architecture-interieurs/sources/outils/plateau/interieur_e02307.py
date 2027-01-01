"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02307'
SCENE='E02307'
ROW={'origin': 'E02307', 'entrance_id': '102307', 'model': 'Cite1', 'sx': '0.759999982', 'sy': '1.088277578', 'sz': '1.233620708', 'shell_width': '12.646399702', 'shell_depth': '12.632276050', 'ground_storey_height': '4.066893310', 'upper_storey_height': '3.384543269', 'storeys': '3', 'door_width': '1.717599960', 'door_height': '2.984057120', 'door_local_x': '0.000000000', 'threshold_x': '2652.511136780', 'threshold_z': '1816.146715698', 'outward_x': '0.597065270', 'outward_z': '0.802192660'}
PROFILE=['Salle des maquettes de ponts de pergolas', 'Salle des maquettes de ponts de pergolas', 'occupants partagent carte et herbier', 'salle_des_maquettes_de_ponts_de_pergolas', 'carte', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:bridge:planter']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
