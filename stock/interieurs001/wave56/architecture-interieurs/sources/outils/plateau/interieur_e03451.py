"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03451'
SCENE='E03451'
ROW={'origin': 'E03451', 'entrance_id': '103451', 'model': 'Cite8', 'sx': '1.239444427', 'sy': '1.045226932', 'sz': '0.852586202', 'shell_width': '20.624355265', 'shell_depth': '8.730482711', 'ground_storey_height': '4.002173921', 'upper_storey_height': '3.250655757', 'storeys': '2', 'door_width': '2.801144405', 'door_height': '2.866012246', 'door_local_x': '0.000000000', 'threshold_x': '4458.928233795', 'threshold_z': '2036.577249146', 'outward_x': '-0.305030528', 'outward_z': '0.952342573'}
PROFILE=['Maison des collecteurs de feuilles de haies', 'Maison des collecteurs de feuilles de haies', 'occupants partagent herbier et graphique', 'maison_des_collecteurs_de_feuilles_de_haies', 'herbier', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:herbariumopen:slate']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
