"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01386'
SCENE='E01386'
ROW={'origin': 'E01386', 'entrance_id': '101386', 'model': 'Cite9', 'sx': '1.093888879', 'sy': '1.073059320', 'sz': '1.032758626', 'shell_width': '18.202310944', 'shell_depth': '10.575448326', 'ground_storey_height': '4.010022681', 'upper_storey_height': '3.337214487', 'storeys': '3', 'door_width': '2.472188866', 'door_height': '2.942328657', 'door_local_x': '0.000000000', 'threshold_x': '1356.260548096', 'threshold_z': '1624.226187744', 'outward_x': '0.648784220', 'outward_z': '-0.760972428'}
PROFILE=['Atelier des navettes à cartes de motifs', 'Atelier des navettes à cartes de motifs', 'occupants partagent formes et carte', 'atelier_des_navettes_à_cartes_de_motifs', 'formes', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:shuttle:routeboard']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
