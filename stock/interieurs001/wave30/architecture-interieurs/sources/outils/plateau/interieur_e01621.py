"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01621'
SCENE='E01621'
ROW={'origin': 'E01621', 'entrance_id': '101621', 'model': 'Cite6', 'sx': '0.738888900', 'sy': '0.952080607', 'sz': '0.911206908', 'shell_width': '12.295111299', 'shell_depth': '9.330758738', 'ground_storey_height': '3.837836928', 'upper_storey_height': '2.960970689', 'storeys': '2', 'door_width': '1.669888914', 'door_height': '2.610605026', 'door_local_x': '0.000000000', 'threshold_x': '2213.078318939', 'threshold_z': '1673.912875061', 'outward_x': '0.501208701', 'outward_z': '-0.865326434'}
PROFILE=['Cercle des jardins de balcon', 'Cercle des jardins de balcon', 'occupants partagent herbier et formes', 'cercle_des_jardins_de_balcon', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:gardenlabel:seedbox']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
