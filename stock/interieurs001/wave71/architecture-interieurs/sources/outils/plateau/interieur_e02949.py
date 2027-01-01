"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02949'
SCENE='E02949'
ROW={'origin': 'E02949', 'entrance_id': '102949', 'model': 'Cite0', 'sx': '1.346111053', 'sy': '1.032019258', 'sz': '0.915517229', 'shell_width': '22.399287930', 'shell_depth': '9.374896422', 'ground_storey_height': '3.951601737', 'upper_storey_height': '3.209579891', 'storeys': '2', 'door_width': '3.042210981', 'door_height': '2.829796804', 'door_local_x': '0.000000000', 'threshold_x': '2738.712974243', 'threshold_z': '1925.993475647', 'outward_x': '-0.600978368', 'outward_z': '-0.799265288'}
PROFILE=['Maison des navettes à poids de fil', 'Maison des navettes à poids de fil', 'occupants partagent formes et effets', 'maison_des_navettes_à_poids_de_fil', 'formes', 'effets', 'effets', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:shuttle:scale']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
