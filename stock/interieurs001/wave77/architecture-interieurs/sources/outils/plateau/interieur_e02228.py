"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02228'
SCENE='E02228'
ROW={'origin': 'E02228', 'entrance_id': '102228', 'model': 'Cite7', 'sx': '1.130000012', 'sy': '1.010528564', 'sz': '0.933620711', 'shell_width': '18.803200201', 'shell_depth': '9.560276083', 'ground_storey_height': '3.628808075', 'upper_storey_height': '3.142743835', 'storeys': '3', 'door_width': '2.553800027', 'door_height': '2.770869324', 'door_local_x': '0.000000000', 'threshold_x': '3137.804368896', 'threshold_z': '1792.704197998', 'outward_x': '0.615936511', 'outward_z': '-0.787795795'}
PROFILE=['Salle des maquettes de ponts en boîtes de pigments', 'Salle des maquettes de ponts en boîtes de pigments', 'occupants partagent carte et formes', 'salle_des_maquettes_de_ponts_en_boîtes_de_pigments', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:bridge:pigmenttray']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
