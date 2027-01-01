"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02719'
SCENE='E02719'
ROW={'origin': 'E02719', 'entrance_id': '102719', 'model': 'Cite1', 'sx': '1.122222236', 'sy': '1.038088799', 'sz': '0.938793082', 'shell_width': '18.673778008', 'shell_depth': '9.613241161', 'ground_storey_height': '3.879337840', 'upper_storey_height': '3.228456163', 'storeys': '3', 'door_width': '2.536222253', 'door_height': '2.846439486', 'door_local_x': '0.000000000', 'threshold_x': '1477.189389648', 'threshold_z': '1891.019579468', 'outward_x': '-0.640913889', 'outward_z': '0.767612784'}
PROFILE=['Maison des soigneurs de plantes', 'Maison des soigneurs de plantes', 'occupants partagent herbier et formes', 'maison_des_soigneurs_de_plantes', 'herbier', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:herbariumopen:duster']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
