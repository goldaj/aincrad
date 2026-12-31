"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_fix_v2 import construire as build,lancer
CLE='e03328'
SCENE='E03328'
ROW={'origin': 'E03328', 'entrance_id': '103328', 'model': 'Cite5', 'sx': '1.045555539', 'sy': '1.110984087', 'sz': '1.262068964', 'shell_width': '17.398044176', 'shell_depth': '12.923586187', 'ground_storey_height': '4.151747533', 'upper_storey_height': '3.455160511', 'storeys': '3', 'door_width': '2.362955519', 'door_height': '3.046318367', 'door_local_x': '0.000000000', 'threshold_x': '1477.014147034', 'threshold_z': '2012.083650513', 'outward_x': '-0.341364034', 'outward_z': '0.939931166'}
PROFILE=['Maison des veilleurs de cour', 'Veilleurs de cour', 'gardiens bénévoles et familles', 'vestiaire_veille', 'sacs', 'coffres', 'lampes', '634c45', 'a58c64', '405b6b', 'd9d1c5', '69594b', 'axes']
INDEX=17
CORRECTION='vestiaire-double'
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,CORRECTION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
