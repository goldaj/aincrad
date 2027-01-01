"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00416'
SCENE='E00416'
ROW={'origin': 'E00416', 'entrance_id': '100416', 'model': 'Cite7', 'sx': '1.180000025', 'sy': '0.992118418', 'sz': '1.114655163', 'shell_width': '19.635200418', 'shell_depth': '11.414068867', 'ground_storey_height': '3.562697240', 'upper_storey_height': '3.085488281', 'storeys': '3', 'door_width': '2.666800057', 'door_height': '2.720388703', 'door_local_x': '0.000000000', 'threshold_x': '2516.784344788', 'threshold_z': '1362.881014709', 'outward_x': '0.564967008', 'outward_z': '-0.825113495'}
PROFILE=['Salle des collectionneurs de graines', 'Salle des collectionneurs de graines', 'occupants partagent herbier et formes', 'collectionneurs_de_graines', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:seedbox:herbariumopen']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
