"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e03889'
SCENE='E03889'
ROW={'origin': 'E03889', 'entrance_id': '103889', 'model': 'Rue4', 'sx': '0.986666689', 'sy': '1.060655594', 'sz': '0.872413781', 'shell_width': '16.418133703', 'shell_depth': '8.933517119', 'ground_storey_height': '4.194892874', 'upper_storey_height': '3.298638897', 'storeys': '2', 'door_width': '1.833226708', 'door_height': '2.830889780', 'door_local_x': '0.000000000', 'threshold_x': '4216.839011383', 'threshold_z': '2124.231593018', 'outward_x': '0.402746693', 'outward_z': '-0.915311478'}
PROFILE=['Librairie des petits traités de formes', 'Traités de formes', 'libraire et étudiants de géométrie', 'traites_chevalet', 'volumes', 'bancs', 'formes', '675343', 'ac9975', '546f81', 'eaddc1', '855955', 'atelier']
INDEX=21
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
