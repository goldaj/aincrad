"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03916'
SCENE='E03916'
ROW={'origin': 'E03916', 'entrance_id': '103916', 'model': 'Cite0', 'sx': '1.117777770', 'sy': '1.091045499', 'sz': '1.124137917', 'shell_width': '18.599822086', 'shell_depth': '11.511172268', 'ground_storey_height': '4.177613215', 'upper_storey_height': '3.393151501', 'storeys': '2', 'door_width': '2.526177759', 'door_height': '2.991646758', 'door_local_x': '0.000000000', 'threshold_x': '3153.375210114', 'threshold_z': '2140.611478882', 'outward_x': '-0.304864305', 'outward_z': '0.952395798'}
PROFILE=['Salle des toupies de fête et de sonnerie', 'Salle des toupies de fête et de sonnerie', 'occupants partagent jetons et effets', 'salle_des_toupies_de_fête_et_de_sonnerie', 'jetons', 'effets', 'effets', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:top:bottle']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
