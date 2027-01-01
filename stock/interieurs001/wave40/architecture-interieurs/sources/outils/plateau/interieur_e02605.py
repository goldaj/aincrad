"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02605'
SCENE='E02605'
ROW={'origin': 'E02605', 'entrance_id': '102605', 'model': 'Cite3', 'sx': '1.182777773', 'sy': '1.103226304', 'sz': '0.961206904', 'shell_width': '19.681422148', 'shell_depth': '9.842758696', 'ground_storey_height': '3.961685658', 'upper_storey_height': '3.431033806', 'storeys': '3', 'door_width': '2.673077768', 'door_height': '3.025046526', 'door_local_x': '0.000000000', 'threshold_x': '4043.248665924', 'threshold_z': '1861.657425842', 'outward_x': '0.227331212', 'outward_z': '-0.973817498'}
PROFILE=['Cercle des anciens tisserands', 'Cercle des anciens tisserands', 'occupants partagent formes et lettres', 'cercle_des_anciens_tisserands', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:loom:bookrest']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
