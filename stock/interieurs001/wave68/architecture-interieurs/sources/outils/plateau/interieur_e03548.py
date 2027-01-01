"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03548'
SCENE='E03548'
ROW={'origin': 'E03548', 'entrance_id': '103548', 'model': 'Cite11', 'sx': '0.878888875', 'sy': '1.149050593', 'sz': '1.201724100', 'shell_width': '14.624710881', 'shell_depth': '12.305654783', 'ground_storey_height': '4.126240681', 'upper_storey_height': '3.573547345', 'storeys': '3', 'door_width': '1.986288858', 'door_height': '3.150696727', 'door_local_x': '0.000000000', 'threshold_x': '2151.887303696', 'threshold_z': '2059.848643799', 'outward_x': '-0.174335671', 'outward_z': '0.984686282'}
PROFILE=['Salle des maîtres de toupie et de cloche', 'Salle des maîtres de toupie et de cloche', 'occupants partagent jetons et effets', 'salle_des_maîtres_de_toupie_et_de_cloche', 'jetons', 'effets', 'effets', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:top:bell']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
