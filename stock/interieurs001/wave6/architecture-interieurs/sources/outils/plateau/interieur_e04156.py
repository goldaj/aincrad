"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e04156'
SCENE='E04156'
ROW={'origin': 'E04156', 'entrance_id': '104156', 'model': 'Cite9', 'sx': '1.081111119', 'sy': '1.090884805', 'sz': '1.151724176', 'shell_width': '17.989689018', 'shell_depth': '11.793655566', 'ground_storey_height': '4.076636515', 'upper_storey_height': '3.392651743', 'storeys': '3', 'door_width': '2.443311129', 'door_height': '2.991206135', 'door_local_x': '0.000000000', 'threshold_x': '3004.573868866', 'threshold_z': '2182.237877808', 'outward_x': '-0.263873047', 'outward_z': '0.964557419'}
PROFILE=['Maison des collections de petits vases', 'Collections de vases', 'familles et petites poteries décoratives', 'vases_collection', 'pots', 'rangement', 'tasses', '6a445a', 'ba6a8b', '5d6b48', 'deafbd', '576175', 'cabinet']
INDEX=25
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
