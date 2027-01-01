"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03301'
SCENE='E03301'
ROW={'origin': 'E03301', 'entrance_id': '103301', 'model': 'Cite2', 'sx': '1.314444421', 'sy': '1.019519806', 'sz': '0.958620689', 'shell_width': '21.872355171', 'shell_depth': '9.816275860', 'ground_storey_height': '4.109684338', 'upper_storey_height': '3.170706596', 'storeys': '2', 'door_width': '2.970644392', 'door_height': '2.795523308', 'door_local_x': '0.000000000', 'threshold_x': '1156.260290527', 'threshold_z': '2004.624173889', 'outward_x': '-0.075326809', 'outward_z': '0.997158900'}
PROFILE=['Salle des jeux à toupies', 'Salle des jeux à toupies', 'occupants partagent jetons et graphique', 'salle_des_jeux_à_toupies', 'jetons', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:top:bell']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
