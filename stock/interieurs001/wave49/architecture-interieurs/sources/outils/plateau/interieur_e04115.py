"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04115'
SCENE='E04115'
ROW={'origin': 'E04115', 'entrance_id': '104115', 'model': 'Cite6', 'sx': '1.254444416', 'sy': '0.969723284', 'sz': '1.229310315', 'shell_width': '20.873955077', 'shell_depth': '12.588137630', 'ground_storey_height': '3.908954559', 'upper_storey_height': '3.015839414', 'storeys': '2', 'door_width': '2.835044379', 'door_height': '2.658981245', 'door_local_x': '0.000000000', 'threshold_x': '1843.186872864', 'threshold_z': '2163.678501587', 'outward_x': '-0.338902130', 'outward_z': '-0.940821634'}
PROFILE=['Salle des essais de bougeoirs publics', 'Salle des essais de bougeoirs publics', 'occupants partagent formes et graphique', 'salle_des_essais_de_bougeoirs_publics', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:candlestand:tilemodel']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
