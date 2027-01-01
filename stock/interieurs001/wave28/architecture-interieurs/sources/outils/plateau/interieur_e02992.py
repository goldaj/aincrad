"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02992'
SCENE='E02992'
ROW={'origin': 'E02992', 'entrance_id': '102992', 'model': 'Cite10', 'sx': '0.814999995', 'sy': '1.017762780', 'sz': '0.954310366', 'shell_width': '13.561599924', 'shell_depth': '9.772138143', 'ground_storey_height': '4.102601767', 'upper_storey_height': '3.165242246', 'storeys': '2', 'door_width': '1.841899990', 'door_height': '2.790705543', 'door_local_x': '0.000000000', 'threshold_x': '1221.659326439', 'threshold_z': '1944.334274902', 'outward_x': '-0.094282070', 'outward_z': '0.995545524'}
PROFILE=['Salle des jeux d adresse', 'Salle des jeux d adresse', 'occupants partagent jetons et pions', 'salle_des_jeux_d_adresse', 'jetons', 'effets', 'pions', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:top:gameboard']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
