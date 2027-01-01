"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03906'
SCENE='E03906'
ROW={'origin': 'E03906', 'entrance_id': '103906', 'model': 'Cite10', 'sx': '1.152777763', 'sy': '1.016094089', 'sz': '1.036206911', 'shell_width': '19.182221980', 'shell_depth': '10.610758772', 'ground_storey_height': '4.095875271', 'upper_storey_height': '3.160052615', 'storeys': '2', 'door_width': '2.605277745', 'door_height': '2.786129991', 'door_local_x': '0.000000000', 'threshold_x': '2099.984337006', 'threshold_z': '2126.392476196', 'outward_x': '0.242091251', 'outward_z': '-0.970253486'}
PROFILE=['Foyer des herboristes de voyage', 'Foyer des herboristes de voyage', 'occupants partagent herbier et carte', 'foyer_des_herboristes_de_voyage', 'herbier', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:herbbox:routeboard']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
