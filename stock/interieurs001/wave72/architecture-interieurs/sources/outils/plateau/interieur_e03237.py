"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03237'
SCENE='E03237'
ROW={'origin': 'E03237', 'entrance_id': '103237', 'model': 'Cite0', 'sx': '0.861111109', 'sy': '1.051264048', 'sz': '0.823275856', 'shell_width': '14.328888852', 'shell_depth': '8.430344767', 'ground_storey_height': '4.025290038', 'upper_storey_height': '3.269431188', 'storeys': '2', 'door_width': '1.946111106', 'door_height': '2.882566019', 'door_local_x': '0.000000000', 'threshold_x': '4246.133863678', 'threshold_z': '1991.341962280', 'outward_x': '-0.395224884', 'outward_z': '0.918584395'}
PROFILE=['Bureau des pesées des maquettes de ponts', 'Bureau des pesées des maquettes de ponts', 'occupants partagent formes et carte', 'bureau_des_pesées_des_maquettes_de_ponts', 'formes', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:scale:bridge']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
