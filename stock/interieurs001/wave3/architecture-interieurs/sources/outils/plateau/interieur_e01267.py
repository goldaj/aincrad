"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e01267'
SCENE='E01267'
ROW={'origin': 'E01267', 'entrance_id': '101267', 'model': 'Cite2', 'sx': '1.316111152', 'sy': '1.039843917', 'sz': '1.087069015', 'shell_width': '21.900089569', 'shell_depth': '11.131586711', 'ground_storey_height': '4.191610829', 'upper_storey_height': '3.233914582', 'storeys': '2', 'door_width': '2.974411203', 'door_height': '2.851252020', 'door_local_x': '0.000000000', 'threshold_x': '2217.385165825', 'threshold_z': '1596.037955933', 'outward_x': '-0.036818124', 'outward_z': '-0.999321983'}
PROFILE=['Maison des artisans débutants en bois', 'Artisans du bois', 'voisins qui partagent échantillons de menuiserie', 'bois_assemblages', 'formes', 'étagères', 'gabarits', '614a32', 'b89b6f', '776d47', 'e1d1b3', '5f7562', 'atelier']
INDEX=4
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
