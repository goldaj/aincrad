"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00297'
SCENE='E00297'
ROW={'origin': 'E00297', 'entrance_id': '100297', 'model': 'Cite7', 'sx': '0.927777766', 'sy': '1.086563706', 'sz': '1.009482768', 'shell_width': '15.438222018', 'shell_depth': '10.337103546', 'ground_storey_height': '3.901850270', 'upper_storey_height': '3.379213127', 'storeys': '3', 'door_width': '2.096777750', 'door_height': '2.979357683', 'door_local_x': '0.000000000', 'threshold_x': '3037.419505920', 'threshold_z': '1323.653769836', 'outward_x': '-0.617310509', 'outward_z': '-0.786719604'}
PROFILE=['Salle des tournois de toupie sur tissu de table', 'Salle des tournois de toupie sur tissu de table', 'occupants partagent jetons et formes', 'salle_des_tournois_de_toupie_sur_tissu_de_table', 'jetons', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:top:weavepanel']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
