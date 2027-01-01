"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03316'
SCENE='E03316'
ROW={'origin': 'E03316', 'entrance_id': '103316', 'model': 'Cite8', 'sx': '0.768333315', 'sy': '1.040022016', 'sz': '1.264655230', 'shell_width': '12.785066359', 'shell_depth': '12.950069553', 'ground_storey_height': '3.982244298', 'upper_storey_height': '3.234468468', 'storeys': '2', 'door_width': '1.736433291', 'door_height': '2.851740367', 'door_local_x': '0.000000000', 'threshold_x': '3508.397718277', 'threshold_z': '1996.669518433', 'outward_x': '-0.140901233', 'outward_z': '-0.990023658'}
PROFILE=['Salle de démonstration des peignes de métier', 'Salle de démonstration des peignes de métier', 'occupants partagent formes et graphique', 'salle_de_démonstration_des_peignes_de_métier', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:comb:slate']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
