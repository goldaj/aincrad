"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02092'
SCENE='E02092'
ROW={'origin': 'E02092', 'entrance_id': '102092', 'model': 'Cite1', 'sx': '1.131666659', 'sy': '1.063187242', 'sz': '1.152586199', 'shell_width': '18.830933203', 'shell_depth': '11.802482682', 'ground_storey_height': '3.973130722', 'upper_storey_height': '3.306512321', 'storeys': '3', 'door_width': '2.557566649', 'door_height': '2.915259416', 'door_local_x': '0.000000000', 'threshold_x': '2194.262865295', 'threshold_z': '1766.993820801', 'outward_x': '0.515636344', 'outward_z': '-0.856807540'}
PROFILE=['Salle des maquettes de ponts de jardin nocturne', 'Salle des maquettes de ponts de jardin nocturne', 'occupants partagent carte et herbier', 'salle_des_maquettes_de_ponts_de_jardin_nocturne', 'carte', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:bridge:planter']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
