"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04022'
SCENE='E04022'
ROW={'origin': 'E04022', 'entrance_id': '104022', 'model': 'Cite6', 'sx': '0.715555533', 'sy': '1.012412429', 'sz': '1.246551723', 'shell_width': '11.906844075', 'shell_depth': '12.764689643', 'ground_storey_height': '4.081034501', 'upper_storey_height': '3.148602654', 'storeys': '2', 'door_width': '1.617155505', 'door_height': '2.776034880', 'door_local_x': '0.000000000', 'threshold_x': '4861.788761597', 'threshold_z': '2160.090770264', 'outward_x': '0.609315150', 'outward_z': '0.792928148'}
PROFILE=['Cercle des albums et carnets personnels', 'Cercle des albums et carnets personnels', 'occupants partagent souvenirs et volumes', 'albums_et_carnets_personnels', 'souvenirs', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:memorybox:ledgeropen']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
