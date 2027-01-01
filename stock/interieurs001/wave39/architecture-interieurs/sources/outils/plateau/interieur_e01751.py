"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01751'
SCENE='E01751'
ROW={'origin': 'E01751', 'entrance_id': '101751', 'model': 'Cite5', 'sx': '0.761111107', 'sy': '1.079232216', 'sz': '1.199137972', 'shell_width': '12.664888816', 'shell_depth': '12.279172833', 'ground_storey_height': '4.033090791', 'upper_storey_height': '3.356412191', 'storeys': '3', 'door_width': '1.720111101', 'door_height': '2.959254736', 'door_local_x': '0.000000000', 'threshold_x': '3125.339134827', 'threshold_z': '1707.421339111', 'outward_x': '-0.509942521', 'outward_z': '0.860208478'}
PROFILE=['Atelier des cadres de relief', 'Atelier des cadres de relief', 'occupants partagent formes et graphique', 'atelier_des_cadres_de_relief', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:moulding:tilemodel']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
