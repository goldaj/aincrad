"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00207'
SCENE='E00207'
ROW={'origin': 'E00207', 'entrance_id': '100207', 'model': 'Cite5', 'sx': '0.979444447', 'sy': '1.009120107', 'sz': '0.852586218', 'shell_width': '16.297955598', 'shell_depth': '8.730482869', 'ground_storey_height': '3.771081839', 'upper_storey_height': '3.138363532', 'storeys': '3', 'door_width': '2.213544450', 'door_height': '2.767007333', 'door_local_x': '0.000000000', 'threshold_x': '2944.449360962', 'threshold_z': '1290.746496582', 'outward_x': '-0.602651013', 'outward_z': '-0.798004860'}
PROFILE=['Maison des jeux aux jetons et récits', 'Maison des jeux aux jetons et récits', 'famille partage loisir sans pari et lectures', 'jetons_recits', 'jetons', 'effets', 'volumes', '735741', 'b18b5f', '927b64', 'e5dcc9', '59422f', 'lowcase:gameboard:ledgeropen']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
