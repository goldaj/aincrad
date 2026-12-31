"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1318'
SCENE='L1318'
ROW={'origin': 'L1318', 'entrance_id': '301318', 'model': 'Logette1', 'sx': '1.451789379', 'sy': '0.997099996', 'sz': '1.517755628', 'shell_width': '13.542291328', 'shell_depth': '9.567931477', 'ground_storey_height': '4.037257882', 'upper_storey_height': '3.301398085', 'storeys': '2', 'door_width': '2.680003194', 'door_height': '2.868656687', 'door_local_x': '-4.365530663', 'threshold_x': '2602.055473726', 'threshold_z': '4034.986055305', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette du pupitre des récits', 'Logette du pupitre des récits', 'conteur prépare cahiers et supports', 'story_rostrum', 'manuscrit', 'effets', 'plumes', '735741', 'b18b5f', '6f728a', 'e5dcc9', '59422f', 'framed:bookrest:quillstand']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
