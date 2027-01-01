"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01827'
SCENE='E01827'
ROW={'origin': 'E01827', 'entrance_id': '101827', 'model': 'Cite4', 'sx': '0.915000012', 'sy': '0.987572908', 'sz': '1.084482801', 'shell_width': '15.225600199', 'shell_depth': '11.105103884', 'ground_storey_height': '3.781416666', 'upper_storey_height': '3.071351745', 'storeys': '2', 'door_width': '2.067900027', 'door_height': '2.707924915', 'door_local_x': '0.000000000', 'threshold_x': '2673.629912109', 'threshold_z': '1721.370558472', 'outward_x': '0.253926760', 'outward_z': '0.967223449'}
PROFILE=['Atelier des petits cadres de tissage', 'Atelier des petits cadres de tissage', 'occupants partagent textile et formes', 'atelier_des_petits_cadres_de_tissage', 'textile', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:loom:shuttle']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
