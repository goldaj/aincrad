"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e03433'
SCENE='E03433'
ROW={'origin': 'E03433', 'entrance_id': '103433', 'model': 'Cite1', 'sx': '1.014444436', 'sy': '1.106719136', 'sz': '1.078448305', 'shell_width': '16.880355416', 'shell_depth': '11.043310648', 'ground_storey_height': '4.135809412', 'upper_storey_height': '3.441896514', 'storeys': '3', 'door_width': '2.292644426', 'door_height': '3.034623872', 'door_local_x': '0.000000000', 'threshold_x': '2690.576531677', 'threshold_z': '2024.032193298', 'outward_x': '-0.658032601', 'outward_z': '-0.752989440'}
PROFILE=['Maison des ateliers de lecture à voix haute', 'Lecture à voix haute', 'lecteurs à haute voix en petit groupe', 'pupitre_duo', 'manuscrit', 'bancs', 'volumes', '70513d', 'c5a877', '7b605e', 'e7d6b7', '5e6b50', 'theatre']
INDEX=18
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
