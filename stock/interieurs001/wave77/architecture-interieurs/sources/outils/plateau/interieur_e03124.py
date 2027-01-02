"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03124'
SCENE='E03124'
ROW={'origin': 'E03124', 'entrance_id': '103124', 'model': 'Cite9', 'sx': '1.250555548', 'sy': '1.027329803', 'sz': '0.937931020', 'shell_width': '20.809244322', 'shell_depth': '9.604413648', 'ground_storey_height': '3.839131472', 'upper_storey_height': '3.194995686', 'storeys': '3', 'door_width': '2.826255539', 'door_height': '2.816938318', 'door_local_x': '0.000000000', 'threshold_x': '2508.618669739', 'threshold_z': '1962.455075073', 'outward_x': '-0.643723018', 'outward_z': '-0.765258568'}
PROFILE=['Salle des outils de jardin à lumière douce', 'Salle des outils de jardin à lumière douce', 'occupants partagent herbier et effets', 'salle_des_outils_de_jardin_à_lumière_douce', 'herbier', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:rake:candlestand']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
