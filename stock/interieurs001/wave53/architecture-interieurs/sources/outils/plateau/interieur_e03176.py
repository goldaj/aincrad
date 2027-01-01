"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03176'
SCENE='E03176'
ROW={'origin': 'E03176', 'entrance_id': '103176', 'model': 'Cite0', 'sx': '0.754444441', 'sy': '1.056540728', 'sz': '0.861206873', 'shell_width': '12.553955493', 'shell_depth': '8.818758381', 'ground_storey_height': '4.045494446', 'upper_storey_height': '3.285841663', 'storeys': '2', 'door_width': '1.705044436', 'door_height': '2.897034675', 'door_local_x': '0.000000000', 'threshold_x': '3542.371299210', 'threshold_z': '1981.686565247', 'outward_x': '0.168145294', 'outward_z': '0.985762223'}
PROFILE=['Salle des maquettes de ponts doubles', 'Salle des maquettes de ponts doubles', 'occupants partagent carte et formes', 'salle_des_maquettes_de_ponts_doubles', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:bridge:measure']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
