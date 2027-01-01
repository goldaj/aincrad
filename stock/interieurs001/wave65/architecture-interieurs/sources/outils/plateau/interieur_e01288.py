"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01288'
SCENE='E01288'
ROW={'origin': 'E01288', 'entrance_id': '101288', 'model': 'Cite4', 'sx': '1.296111111', 'sy': '1.078380942', 'sz': '1.258620718', 'shell_width': '21.567288882', 'shell_depth': '12.888276155', 'ground_storey_height': '4.129120628', 'upper_storey_height': '3.353764731', 'storeys': '2', 'door_width': '2.929211110', 'door_height': '2.956920544', 'door_local_x': '0.000000000', 'threshold_x': '2934.288869476', 'threshold_z': '1611.995306396', 'outward_x': '0.333477794', 'outward_z': '0.942757955'}
PROFILE=['Maison des copistes de récits de métiers de printemps', 'Maison des copistes de récits de métiers de printemps', 'occupants partagent lettres et herbier', 'maison_des_copistes_de_récits_de_métiers_de_printemps', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:writingcase:planter']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
