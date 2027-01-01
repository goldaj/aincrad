"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03950'
SCENE='E03950'
ROW={'origin': 'E03950', 'entrance_id': '103950', 'model': 'Cite3', 'sx': '1.306111062', 'sy': '1.128426075', 'sz': '1.194827632', 'shell_width': '21.733688070', 'shell_depth': '12.235034955', 'ground_storey_height': '4.052178035', 'upper_storey_height': '3.509405093', 'storeys': '3', 'door_width': '2.951811000', 'door_height': '3.094144298', 'door_local_x': '0.000000000', 'threshold_x': '3081.981017914', 'threshold_z': '2146.964887085', 'outward_x': '-0.305529128', 'outward_z': '0.952182730'}
PROFILE=['Maison des bouteilles et collations', 'Maison des bouteilles et collations', 'occupants partagent tasses et formes', 'maison_des_bouteilles_et_collations', 'tasses', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:bottle:breadboard']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
