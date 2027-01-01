"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02249'
SCENE='E02249'
ROW={'origin': 'E02249', 'entrance_id': '102249', 'model': 'Cite6', 'sx': '1.167777793', 'sy': '1.039116979', 'sz': '1.139655216', 'shell_width': '19.431822473', 'shell_depth': '11.670069411', 'ground_storey_height': '4.188680541', 'upper_storey_height': '3.231653804', 'storeys': '2', 'door_width': '2.639177812', 'door_height': '2.849258755', 'door_local_x': '0.000000000', 'threshold_x': '3861.118668060', 'threshold_z': '1796.711271973', 'outward_x': '0.433344522', 'outward_z': '-0.901228342'}
PROFILE=["Cercle des fabricants d'ardoises", "Cercle des fabricants d'ardoises", 'occupants partagent graphique et formes', "cercle_des_fabricants_d'ardoises", 'graphique', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:slate:moulding']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
