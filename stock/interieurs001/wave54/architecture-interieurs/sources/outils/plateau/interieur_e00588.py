"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00588'
SCENE='E00588'
ROW={'origin': 'E00588', 'entrance_id': '100588', 'model': 'Cite5', 'sx': '1.200555564', 'sy': '1.045393586', 'sz': '1.042241372', 'shell_width': '19.977244583', 'shell_depth': '10.672551644', 'ground_storey_height': '3.906635831', 'upper_storey_height': '3.251174053', 'storeys': '3', 'door_width': '2.713255574', 'door_height': '2.866469213', 'door_local_x': '0.000000000', 'threshold_x': '1732.999564514', 'threshold_z': '1415.178979187', 'outward_x': '-0.616623738', 'outward_z': '-0.787258005'}
PROFILE=['Bureau des parcours de petits marchés', 'Bureau des parcours de petits marchés', 'occupants partagent carte et lettres', 'bureau_des_parcours_de_petits_marchés', 'carte', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:routeboard:scale']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
