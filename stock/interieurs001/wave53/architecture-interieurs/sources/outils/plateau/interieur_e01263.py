"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01263'
SCENE='E01263'
ROW={'origin': 'E01263', 'entrance_id': '101263', 'model': 'Cite2', 'sx': '1.091111122', 'sy': '0.953818858', 'sz': '0.950862039', 'shell_width': '18.156089078', 'shell_depth': '9.736827280', 'ground_storey_height': '3.844843815', 'upper_storey_height': '2.966376647', 'storeys': '2', 'door_width': '2.465911137', 'door_height': '2.615371308', 'door_local_x': '0.000000000', 'threshold_x': '3862.909879150', 'threshold_z': '1596.764241333', 'outward_x': '0.577145165', 'outward_z': '-0.816641573'}
PROFILE=['Foyer des couseurs de petites poches', 'Foyer des couseurs de petites poches', 'occupants partagent formes et lettres', 'foyer_des_couseurs_de_petites_poches', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:sewingbox:shuttle']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
