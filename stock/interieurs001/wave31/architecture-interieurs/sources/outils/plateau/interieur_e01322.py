"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01322'
SCENE='E01322'
ROW={'origin': 'E01322', 'entrance_id': '101322', 'model': 'Cite7', 'sx': '0.846666667', 'sy': '1.066780090', 'sz': '0.867241352', 'shell_width': '14.088533339', 'shell_depth': '8.880551447', 'ground_storey_height': '3.830807304', 'upper_storey_height': '3.317686081', 'storeys': '3', 'door_width': '1.913466667', 'door_height': '2.925111008', 'door_local_x': '0.000000000', 'threshold_x': '3848.143091736', 'threshold_z': '1609.390000916', 'outward_x': '0.588491019', 'outward_z': '-0.808503754'}
PROFILE=['Cercle des pots de balcon', 'Cercle des pots de balcon', 'occupants partagent herbier et formes', 'cercle_des_pots_de_balcon', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:planter:gardenlabel']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
