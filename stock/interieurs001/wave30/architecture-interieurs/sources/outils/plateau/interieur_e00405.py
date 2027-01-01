"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00405'
SCENE='E00405'
ROW={'origin': 'E00405', 'entrance_id': '100405', 'model': 'Cite7', 'sx': '0.725555572', 'sy': '0.964100838', 'sz': '1.056034501', 'shell_width': '12.073244718', 'shell_depth': '10.813793293', 'ground_storey_height': '3.462086108', 'upper_storey_height': '2.998353605', 'storeys': '3', 'door_width': '1.639755593', 'door_height': '2.643564497', 'door_local_x': '0.000000000', 'threshold_x': '2983.190204468', 'threshold_z': '1359.883757019', 'outward_x': '-0.604738101', 'outward_z': '-0.796424403'}
PROFILE=['Maison des jeux aux petites balances', 'Maison des jeux aux petites balances', 'occupants partagent jetons et formes', 'maison_des_jeux_aux_petites_balances', 'jetons', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:gameboard:scale']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
