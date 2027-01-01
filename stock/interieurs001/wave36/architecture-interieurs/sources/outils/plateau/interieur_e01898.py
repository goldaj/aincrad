"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01898'
SCENE='E01898'
ROW={'origin': 'E01898', 'entrance_id': '101898', 'model': 'Cite5', 'sx': '0.895555559', 'sy': '1.055069208', 'sz': '0.981896573', 'shell_width': '14.902044498', 'shell_depth': '10.054620909', 'ground_storey_height': '3.942793631', 'upper_storey_height': '3.281265237', 'storeys': '3', 'door_width': '2.023955563', 'door_height': '2.892999769', 'door_local_x': '0.000000000', 'threshold_x': '2163.902622375', 'threshold_z': '1736.100034790', 'outward_x': '-0.564390818', 'outward_z': '0.825507725'}
PROFILE=['Atelier des plans de petites cours', 'Atelier des plans de petites cours', 'occupants partagent carte et maquette', 'atelier_des_plans_de_petites_cours', 'carte', 'effets', 'maquette', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:routeboard:scale']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
