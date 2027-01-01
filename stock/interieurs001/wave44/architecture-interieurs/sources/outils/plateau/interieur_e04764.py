"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04764'
SCENE='E04764'
ROW={'origin': 'E04764', 'entrance_id': '104764', 'model': 'Cite8', 'sx': '1.123888902', 'sy': '1.096537828', 'sz': '0.893965531', 'shell_width': '18.701511323', 'shell_depth': '9.154207033', 'ground_storey_height': '4.198643345', 'upper_storey_height': '3.410232646', 'storeys': '2', 'door_width': '2.539988918', 'door_height': '3.006706726', 'door_local_x': '0.000000000', 'threshold_x': '4166.328310013', 'threshold_z': '2272.875101929', 'outward_x': '0.279326304', 'outward_z': '-0.960196238'}
PROFILE=['Maison des navettes de petits métiers', 'Maison des navettes de petits métiers', 'occupants partagent formes et graphique', 'maison_des_navettes_de_petits_métiers', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:shuttle:tilemodel']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
