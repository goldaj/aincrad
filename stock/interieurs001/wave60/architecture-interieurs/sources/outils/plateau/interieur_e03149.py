"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03149'
SCENE='E03149'
ROW={'origin': 'E03149', 'entrance_id': '103149', 'model': 'Cite9', 'sx': '1.108333320', 'sy': '0.937709808', 'sz': '1.197413806', 'shell_width': '18.442666453', 'shell_depth': '12.261517378', 'ground_storey_height': '3.504221554', 'upper_storey_height': '2.916277504', 'storeys': '3', 'door_width': '2.504833304', 'door_height': '2.571200294', 'door_local_x': '0.000000000', 'threshold_x': '2092.294823532', 'threshold_z': '1977.298830566', 'outward_x': '-0.206374972', 'outward_z': '0.978472979'}
PROFILE=["Maison des collecteurs de feuilles de jardin d'hiver", "Maison des collecteurs de feuilles de jardin d'hiver", 'occupants partagent herbier et lettres', "maison_des_collecteurs_de_feuilles_de_jardin_d'hiver", 'herbier', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:herbariumopen:writingcase']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
