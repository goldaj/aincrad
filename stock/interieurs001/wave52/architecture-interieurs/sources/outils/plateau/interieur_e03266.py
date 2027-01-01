"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03266'
SCENE='E03266'
ROW={'origin': 'E03266', 'entrance_id': '103266', 'model': 'Cite3', 'sx': '0.708888912', 'sy': '1.055311084', 'sz': '1.204310314', 'shell_width': '11.795911488', 'shell_depth': '12.332137615', 'ground_storey_height': '3.789622102', 'upper_storey_height': '3.282017471', 'storeys': '3', 'door_width': '1.602088940', 'door_height': '2.893662992', 'door_local_x': '0.000000000', 'threshold_x': '4470.779851074', 'threshold_z': '2000.436038818', 'outward_x': '-0.322761299', 'outward_z': '0.946480398'}
PROFILE=['Foyer des vanniers de porche', 'Foyer des vanniers de porche', 'occupants partagent formes et lettres', 'foyer_des_vanniers_de_porche', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:braidframe:bookrest']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
