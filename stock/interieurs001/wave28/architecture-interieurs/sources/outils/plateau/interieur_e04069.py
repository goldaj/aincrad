"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04069'
SCENE='E04069'
ROW={'origin': 'E04069', 'entrance_id': '104069', 'model': 'Cite5', 'sx': '1.203333362', 'sy': '1.008923531', 'sz': '1.154310341', 'shell_width': '20.023467140', 'shell_depth': '11.820137894', 'ground_storey_height': '3.770347234', 'upper_storey_height': '3.137752180', 'storeys': '3', 'door_width': '2.719533398', 'door_height': '2.766468321', 'door_local_x': '0.000000000', 'threshold_x': '1301.771584625', 'threshold_z': '2167.234637451', 'outward_x': '-0.341528068', 'outward_z': '0.939871576'}
PROFILE=['Salle des plans d accès aux cours', 'Salle des plans d accès aux cours', 'occupants partagent carte et maquette', 'salle_des_plans_d_accès_aux_cours', 'carte', 'effets', 'maquette', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'shelf:routeboard:modelarch']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
