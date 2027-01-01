"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03375'
SCENE='E03375'
ROW={'origin': 'E03375', 'entrance_id': '103375', 'model': 'Cite6', 'sx': '1.118333319', 'sy': '0.994885325', 'sz': '1.114655167', 'shell_width': '18.609066422', 'shell_depth': '11.414068909', 'ground_storey_height': '4.010382747', 'upper_storey_height': '3.094093362', 'storeys': '2', 'door_width': '2.527433300', 'door_height': '2.727975562', 'door_local_x': '0.000000000', 'threshold_x': '3037.110661621', 'threshold_z': '2020.170186157', 'outward_x': '-0.343331872', 'outward_z': '0.939214153'}
PROFILE=['Maison des relieurs de registres', 'Maison des relieurs de registres', 'occupants partagent lettres et formes', 'maison_des_relieurs_de_registres', 'lettres', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:ledgeropen:bookrest']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
