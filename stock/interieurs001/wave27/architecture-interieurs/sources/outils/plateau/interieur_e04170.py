"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04170'
SCENE='E04170'
ROW={'origin': 'E04170', 'entrance_id': '104170', 'model': 'Cite7', 'sx': '0.715555541', 'sy': '1.008155823', 'sz': '1.098275861', 'shell_width': '11.906844204', 'shell_depth': '11.246344816', 'ground_storey_height': '3.620287560', 'upper_storey_height': '3.135364609', 'storeys': '3', 'door_width': '1.617155523', 'door_height': '2.764363266', 'door_local_x': '0.000000000', 'threshold_x': '2047.061613770', 'threshold_z': '2174.287539673', 'outward_x': '-0.453212783', 'outward_z': '-0.891402363'}
PROFILE=['Maison des préparation des pots décorés', 'Maison des préparation des pots décorés', 'occupants partagent graphique et formes', 'préparation_des_pots_décorés', 'graphique', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:bottle:tilemodel']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
