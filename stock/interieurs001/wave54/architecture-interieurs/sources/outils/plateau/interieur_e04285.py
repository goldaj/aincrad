"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04285'
SCENE='E04285'
ROW={'origin': 'E04285', 'entrance_id': '104285', 'model': 'Cite3', 'sx': '0.901666662', 'sy': '0.930685222', 'sz': '1.228448308', 'shell_width': '15.003733263', 'shell_depth': '12.579310669', 'ground_storey_height': '3.342090633', 'upper_storey_height': '2.894431041', 'storeys': '3', 'door_width': '2.037766657', 'door_height': '2.551938879', 'door_local_x': '0.000000000', 'threshold_x': '2795.876876831', 'threshold_z': '2194.321710510', 'outward_x': '-0.653948937', 'outward_z': '-0.756538689'}
PROFILE=["Foyer des herboristes d'automne", "Foyer des herboristes d'automne", 'occupants partagent herbier et formes', "foyer_des_herboristes_d'automne", 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:herbbox:rake']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
