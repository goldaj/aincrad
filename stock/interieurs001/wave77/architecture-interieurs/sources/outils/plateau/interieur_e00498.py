"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00498'
SCENE='E00498'
ROW={'origin': 'E00498', 'entrance_id': '100498', 'model': 'Cite11', 'sx': '0.867222203', 'sy': '1.031218410', 'sz': '1.043103446', 'shell_width': '14.430577459', 'shell_depth': '10.681379285', 'ground_storey_height': '3.703105309', 'upper_storey_height': '3.207089254', 'storeys': '3', 'door_width': '1.959922179', 'door_height': '2.827600879', 'door_local_x': '0.000000000', 'threshold_x': '2697.140081787', 'threshold_z': '1396.990566711', 'outward_x': '0.484962267', 'outward_z': '0.874535076'}
PROFILE=['Salle des tournois de toupie sur petits tapis', 'Salle des tournois de toupie sur petits tapis', 'occupants partagent jetons et formes', 'salle_des_tournois_de_toupie_sur_petits_tapis', 'jetons', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:top:weavepanel']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
