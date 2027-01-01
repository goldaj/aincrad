"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04089'
SCENE='E04089'
ROW={'origin': 'E04089', 'entrance_id': '104089', 'model': 'Cite4', 'sx': '0.798333330', 'sy': '1.034428596', 'sz': '1.131896603', 'shell_width': '13.284266616', 'shell_depth': '11.590621215', 'ground_storey_height': '3.960827096', 'upper_storey_height': '3.217072935', 'storeys': '2', 'door_width': '1.804233326', 'door_height': '2.836403212', 'door_local_x': '0.000000000', 'threshold_x': '3316.024696808', 'threshold_z': '2170.923591309', 'outward_x': '-0.347753981', 'outward_z': '0.937585819'}
PROFILE=['Cabinet de bouteilles à modèles de pont', 'Cabinet de bouteilles à modèles de pont', 'occupants partagent formes et carte', 'cabinet_de_bouteilles_à_modèles_de_pont', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:bottle:bridge']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
