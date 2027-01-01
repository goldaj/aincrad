"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04429'
SCENE='E04429'
ROW={'origin': 'E04429', 'entrance_id': '104429', 'model': 'Cite0', 'sx': '1.058333328', 'sy': '0.995551348', 'sz': '1.188793091', 'shell_width': '17.610666579', 'shell_depth': '12.173241252', 'ground_storey_height': '3.811966110', 'upper_storey_height': '3.096164691', 'storeys': '2', 'door_width': '2.391833321', 'door_height': '2.729801795', 'door_local_x': '0.000000000', 'threshold_x': '3278.720405273', 'threshold_z': '2228.819418335', 'outward_x': '-0.346608258', 'outward_z': '0.938009976'}
PROFILE=['Atelier des peignes à petites dents régulières', 'Atelier des peignes à petites dents régulières', 'occupants partagent formes et graphique', 'atelier_des_peignes_à_petites_dents_régulières', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:comb:scale']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
