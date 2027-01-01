"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04587'
SCENE='E04587'
ROW={'origin': 'E04587', 'entrance_id': '104587', 'model': 'Cite6', 'sx': '1.042777781', 'sy': '0.953061163', 'sz': '0.893103488', 'shell_width': '17.351822280', 'shell_depth': '9.145379720', 'ground_storey_height': '3.841789550', 'upper_storey_height': '2.964020218', 'storeys': '2', 'door_width': '2.356677786', 'door_height': '2.613293710', 'door_local_x': '0.000000000', 'threshold_x': '2698.184305725', 'threshold_z': '2251.448466187', 'outward_x': '0.659214610', 'outward_z': '0.751954851'}
PROFILE=['Cercle des décorateurs de seuil', 'Cercle des décorateurs de seuil', 'occupants partagent graphique et formes', 'cercle_des_décorateurs_de_seuil', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:modelarch:slate']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
