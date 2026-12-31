"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e02665'
SCENE='E02665'
ROW={'origin': 'E02665', 'entrance_id': '102665', 'model': 'Cite6', 'sx': '1.056666645', 'sy': '0.950772107', 'sz': '1.112068920', 'shell_width': '17.582932973', 'shell_depth': '11.387585745', 'ground_storey_height': '3.832562362', 'upper_storey_height': '2.956901252', 'storeys': '2', 'door_width': '2.388066618', 'door_height': '2.607017116', 'door_local_x': '0.000000000', 'threshold_x': '4257.191042023', 'threshold_z': '1883.684159546', 'outward_x': '-0.335287162', 'outward_z': '0.942115980'}
PROFILE=['Maison du groupe des promeneurs de ponts', 'Promeneurs de ponts', 'voisins qui gardent des souvenirs de promenades', 'promenade_ponts', 'maquette', 'coffres', 'manuscrit', '675944', 'a88f65', '637d80', 'e1d6b8', '8b6a58', 'cabinet']
INDEX=12
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
