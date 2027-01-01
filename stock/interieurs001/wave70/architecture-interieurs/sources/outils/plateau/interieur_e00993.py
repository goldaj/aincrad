"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00993'
SCENE='E00993'
ROW={'origin': 'E00993', 'entrance_id': '100993', 'model': 'Cite7', 'sx': '0.905555542', 'sy': '1.009557843', 'sz': '1.043103437', 'shell_width': '15.068444223', 'shell_depth': '10.681379198', 'ground_storey_height': '3.625322215', 'upper_storey_height': '3.139724892', 'storeys': '3', 'door_width': '2.046555525', 'door_height': '2.768207606', 'door_local_x': '0.000000000', 'threshold_x': '4055.225624084', 'threshold_z': '1527.608013611', 'outward_x': '0.487859666', 'outward_z': '-0.872922074'}
PROFILE=['Maison des jeux tournoyants au marché couvert', 'Maison des jeux tournoyants au marché couvert', 'occupants partagent jetons et formes', 'maison_des_jeux_tournoyants_au_marché_couvert', 'jetons', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:top:bottle']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
