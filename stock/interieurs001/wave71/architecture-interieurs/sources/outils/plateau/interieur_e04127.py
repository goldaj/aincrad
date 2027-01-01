"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04127'
SCENE='E04127'
ROW={'origin': 'E04127', 'entrance_id': '104127', 'model': 'Cite0', 'sx': '1.400555599', 'sy': '1.061888218', 'sz': '0.862068975', 'shell_width': '23.305245172', 'shell_depth': '8.827586306', 'ground_storey_height': '4.065969986', 'upper_storey_height': '3.302472358', 'storeys': '2', 'door_width': '3.165255654', 'door_height': '2.911697494', 'door_local_x': '0.000000000', 'threshold_x': '4974.919003601', 'threshold_z': '2168.404818420', 'outward_x': '-0.655004613', 'outward_z': '-0.755624878'}
PROFILE=['Foyer des repas pour équipes de nettoyage', 'Foyer des repas pour équipes de nettoyage', 'occupants partagent effets et lettres', 'foyer_des_repas_pour_équipes_de_nettoyage', 'effets', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:breadboard:duster']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
