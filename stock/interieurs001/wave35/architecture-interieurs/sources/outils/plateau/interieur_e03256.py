"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03256'
SCENE='E03256'
ROW={'origin': 'E03256', 'entrance_id': '103256', 'model': 'Cite0', 'sx': '1.106111122', 'sy': '0.987477481', 'sz': '1.047413822', 'shell_width': '18.405689067', 'shell_depth': '10.725517538', 'ground_storey_height': '3.781051276', 'upper_storey_height': '3.071054967', 'storeys': '2', 'door_width': '2.499811135', 'door_height': '2.707663254', 'door_local_x': '0.000000000', 'threshold_x': '3114.306674194', 'threshold_z': '1996.519443359', 'outward_x': '-0.546978905', 'outward_z': '0.837146390'}
PROFILE=['Cercle des cahiers de promenades', 'Cercle des cahiers de promenades', 'occupants partagent carte et volumes', 'cercle_des_cahiers_de_promenades', 'carte', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:routeboard:ledgeropen']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
