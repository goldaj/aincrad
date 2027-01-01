"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03208'
SCENE='E03208'
ROW={'origin': 'E03208', 'entrance_id': '103208', 'model': 'Cite5', 'sx': '1.091111102', 'sy': '1.110841274', 'sz': '1.055172417', 'shell_width': '18.156088739', 'shell_depth': '10.804965551', 'ground_storey_height': '4.151213842', 'upper_storey_height': '3.454716363', 'storeys': '3', 'door_width': '2.465911091', 'door_height': '3.045926774', 'door_local_x': '0.000000000', 'threshold_x': '2536.900600281', 'threshold_z': '1978.713925781', 'outward_x': '-0.647721088', 'outward_z': '-0.761877544'}
PROFILE=['Maison des collecteurs de feuilles de jardin de printemps', 'Maison des collecteurs de feuilles de jardin de printemps', 'occupants partagent herbier et lettres', 'maison_des_collecteurs_de_feuilles_de_jardin_de_printemps', 'herbier', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:herbariumopen:quillstand']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
