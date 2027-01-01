"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00856'
SCENE='E00856'
ROW={'origin': 'E00856', 'entrance_id': '100856', 'model': 'Cite4', 'sx': '0.988333360', 'sy': '0.938552678', 'sz': '1.181896531', 'shell_width': '16.445867114', 'shell_depth': '12.102620474', 'ground_storey_height': '3.593718203', 'upper_storey_height': '2.918898827', 'storeys': '2', 'door_width': '2.233633394', 'door_height': '2.573511442', 'door_local_x': '0.000000000', 'threshold_x': '1899.942087708', 'threshold_z': '1491.248601074', 'outward_x': '-0.440879343', 'outward_z': '-0.897566379'}
PROFILE=['Bureau des parcours des cours de jardin de fête', 'Bureau des parcours des cours de jardin de fête', 'occupants partagent carte et herbier', 'bureau_des_parcours_des_cours_de_jardin_de_fête', 'carte', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:routeboard:planter']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
