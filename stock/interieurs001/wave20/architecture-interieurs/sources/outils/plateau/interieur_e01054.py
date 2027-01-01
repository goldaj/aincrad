"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e01054'
SCENE='E01054'
ROW={'origin': 'E01054', 'entrance_id': '101054', 'model': 'Cite7', 'sx': '0.957222221', 'sy': '1.057370782', 'sz': '1.048275803', 'shell_width': '15.928177761', 'shell_depth': '10.734344221', 'ground_storey_height': '3.797018478', 'upper_storey_height': '3.288423132', 'storeys': '3', 'door_width': '2.163322220', 'door_height': '2.899310684', 'door_local_x': '0.000000000', 'threshold_x': '2165.109753914', 'threshold_z': '1541.422415771', 'outward_x': '-0.059654823', 'outward_z': '-0.998219065'}
PROFILE=['Cercle du jardin communal', 'Cercle du jardin communal', 'amateurs partagent boutures et activités de jardin', 'jardin_communal', 'herbier', 'effets', 'pots', '63503c', 'a48764', '6c8390', 'e9dfcf', '504033', 'lowcase:planter:seedbox']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
