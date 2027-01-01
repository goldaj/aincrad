"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04015'
SCENE='E04015'
ROW={'origin': 'E04015', 'entrance_id': '104015', 'model': 'Cite0', 'sx': '0.974444431', 'sy': '1.041994333', 'sz': '1.158620694', 'shell_width': '16.214755334', 'shell_depth': '11.864275910', 'ground_storey_height': '3.989796302', 'upper_storey_height': '3.240602376', 'storeys': '2', 'door_width': '2.202244414', 'door_height': '2.857148462', 'door_local_x': '0.000000000', 'threshold_x': '3858.419188843', 'threshold_z': '2159.156671753', 'outward_x': '-0.234463500', 'outward_z': '0.972124924'}
PROFILE=["Atelier des métiers d'ornement", "Atelier des métiers d'ornement", 'occupants partagent formes et graphique', "atelier_des_métiers_d'ornement", 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:loom:tilemodel']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
