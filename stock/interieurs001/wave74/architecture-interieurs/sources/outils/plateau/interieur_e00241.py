"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00241'
SCENE='E00241'
ROW={'origin': 'E00241', 'entrance_id': '100241', 'model': 'Cite3', 'sx': '1.103888895', 'sy': '1.126738906', 'sz': '1.253448224', 'shell_width': '18.368711213', 'shell_depth': '12.835309814', 'ground_storey_height': '4.046119411', 'upper_storey_height': '3.504157997', 'storeys': '3', 'door_width': '2.494788903', 'door_height': '3.089518080', 'door_local_x': '0.000000000', 'threshold_x': '3236.569718781', 'threshold_z': '1302.379373779', 'outward_x': '0.300705785', 'outward_z': '-0.953716955'}
PROFILE=['Salle des tournois de toupie sur brocart', 'Salle des tournois de toupie sur brocart', 'occupants partagent jetons et formes', 'salle_des_tournois_de_toupie_sur_brocart', 'jetons', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:top:weavepanel']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
