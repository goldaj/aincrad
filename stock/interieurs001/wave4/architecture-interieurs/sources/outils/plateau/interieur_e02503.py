"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e02503'
SCENE='E02503'
ROW={'origin': 'E02503', 'entrance_id': '102503', 'model': 'Cite3', 'sx': '1.198333276', 'sy': '1.166440487', 'sz': '0.905172424', 'shell_width': '19.940265712', 'shell_depth': '9.268965626', 'ground_storey_height': '4.188687788', 'upper_storey_height': '3.627629914', 'storeys': '3', 'door_width': '2.708233204', 'door_height': '3.198379815', 'door_local_x': '0.000000000', 'threshold_x': '1860.926377106', 'threshold_z': '1852.125610352', 'outward_x': '0.476084737', 'outward_z': '0.879399411'}
PROFILE=["Foyer des amateurs de théâtre d'objets", 'Théâtre d’objets', 'amis qui mettent en scène des objets inertes', 'theatre_boite', 'masques', 'banquettes', 'textile', '624446', 'bc9b7a', '875b80', 'e9d4c3', '5f7569', 'theatre']
INDEX=11
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
