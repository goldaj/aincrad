"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02420'
SCENE='E02420'
ROW={'origin': 'E02420', 'entrance_id': '102420', 'model': 'Cite3', 'sx': '1.219444396', 'sy': '1.148920774', 'sz': '1.015517281', 'shell_width': '20.291554757', 'shell_depth': '10.398896960', 'ground_storey_height': '4.125774501', 'upper_storey_height': '3.573143609', 'storeys': '3', 'door_width': '2.755944336', 'door_height': '3.150340764', 'door_local_x': '0.000000000', 'threshold_x': '2949.023718529', 'threshold_z': '1826.682098389', 'outward_x': '-0.066622195', 'outward_z': '-0.997778274'}
PROFILE=['Salle des outils de jardin et tapis végétaux', 'Salle des outils de jardin et tapis végétaux', 'occupants partagent herbier et formes', 'salle_des_outils_de_jardin_et_tapis_végétaux', 'herbier', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:rake:weavepanel']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
