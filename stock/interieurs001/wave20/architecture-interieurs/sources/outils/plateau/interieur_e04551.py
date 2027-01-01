"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e04551'
SCENE='E04551'
ROW={'origin': 'E04551', 'entrance_id': '104551', 'model': 'Cite7', 'sx': '0.856111101', 'sy': '1.121235013', 'sz': '0.864655181', 'shell_width': '14.245688725', 'shell_depth': '8.854069050', 'ground_storey_height': '4.026354932', 'upper_storey_height': '3.487040890', 'storeys': '3', 'door_width': '1.934811089', 'door_height': '3.074426406', 'door_local_x': '0.000000000', 'threshold_x': '2066.773599091', 'threshold_z': '2239.483201904', 'outward_x': '-0.297374863', 'outward_z': '-0.954760803'}
PROFILE=['Salle des ateliers de motifs', 'Salle des ateliers de motifs', 'apprentis assemblent ornementation de bois', 'ateliers_motifs', 'maquette', 'effets', 'formes', '574b41', '988776', '9a7567', 'e5dcc9', '463b33', 'steppedbench:moulding:braidframe']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
