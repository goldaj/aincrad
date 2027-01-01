"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02717'
SCENE='E02717'
ROW={'origin': 'E02717', 'entrance_id': '102717', 'model': 'Cite7', 'sx': '1.272777784', 'sy': '1.053897262', 'sz': '1.052586213', 'shell_width': '21.179022328', 'shell_depth': '10.778482822', 'ground_storey_height': '3.784545066', 'upper_storey_height': '3.277620484', 'storeys': '3', 'door_width': '2.876477792', 'door_height': '2.889786291', 'door_local_x': '0.000000000', 'threshold_x': '3201.858761292', 'threshold_z': '1891.032183838', 'outward_x': '-0.632975614', 'outward_z': '0.774171733'}
PROFILE=['Maison des navettes de la petite guilde de cordage', 'Maison des navettes de la petite guilde de cordage', 'occupants partagent formes et effets', 'maison_des_navettes_de_la_petite_guilde_de_cordage', 'formes', 'effets', 'effets', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:shuttle:rack']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
