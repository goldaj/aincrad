"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04771'
SCENE='E04771'
ROW={'origin': 'E04771', 'entrance_id': '104771', 'model': 'Cite11', 'sx': '1.439999993', 'sy': '1.158886790', 'sz': '0.985344834', 'shell_width': '23.961599886', 'shell_depth': '10.089931101', 'ground_storey_height': '4.161562464', 'upper_storey_height': '3.604137918', 'storeys': '3', 'door_width': '3.254399985', 'door_height': '3.177667579', 'door_local_x': '0.000000000', 'threshold_x': '2287.987481384', 'threshold_z': '2281.871485291', 'outward_x': '-0.609038318', 'outward_z': '0.793140799'}
PROFILE=['École des dessins de chandeliers sur ardoise', 'École des dessins de chandeliers sur ardoise', 'occupants partagent graphique et formes', 'école_des_dessins_de_chandeliers_sur_ardoise', 'graphique', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:slate:candlestand']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
