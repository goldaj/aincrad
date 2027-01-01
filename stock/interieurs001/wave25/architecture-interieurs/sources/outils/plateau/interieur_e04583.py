"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04583'
SCENE='E04583'
ROW={'origin': 'E04583', 'entrance_id': '104583', 'model': 'Cite0', 'sx': '0.927222207', 'sy': '1.006424546', 'sz': '1.083620672', 'shell_width': '15.428977531', 'shell_depth': '11.096275684', 'ground_storey_height': '3.853599588', 'upper_storey_height': '3.129980339', 'storeys': '2', 'door_width': '2.095522189', 'door_height': '2.759616106', 'door_local_x': '0.000000000', 'threshold_x': '2839.398043823', 'threshold_z': '2251.810144653', 'outward_x': '0.616074011', 'outward_z': '0.787688271'}
PROFILE=['Cercle des jeux de table en bois', 'Cercle des jeux de table en bois', 'occupants partagent jetons et pions', 'jeux_de_table_en_bois', 'jetons', 'effets', 'pions', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:gameboard:top']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
