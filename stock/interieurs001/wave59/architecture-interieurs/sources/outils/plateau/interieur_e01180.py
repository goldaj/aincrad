"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01180'
SCENE='E01180'
ROW={'origin': 'E01180', 'entrance_id': '101180', 'model': 'Cite1', 'sx': '1.255555556', 'sy': '1.025698662', 'sz': '1.099999989', 'shell_width': '20.892444457', 'shell_depth': '11.263999885', 'ground_storey_height': '3.833035899', 'upper_storey_height': '3.189922838', 'storeys': '3', 'door_width': '2.837555557', 'door_height': '2.812465731', 'door_local_x': '0.000000000', 'threshold_x': '2125.846352844', 'threshold_z': '1575.278948975', 'outward_x': '0.548001269', 'outward_z': '-0.836477501'}
PROFILE=['Bureau des parcours des cours de lecture', 'Bureau des parcours des cours de lecture', 'occupants partagent carte et lettres', 'bureau_des_parcours_des_cours_de_lecture', 'carte', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:routeboard:quillstand']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
