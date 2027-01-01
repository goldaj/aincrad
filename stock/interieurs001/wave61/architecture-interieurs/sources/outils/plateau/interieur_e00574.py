"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00574'
SCENE='E00574'
ROW={'origin': 'E00574', 'entrance_id': '100574', 'model': 'Cite5', 'sx': '0.894444430', 'sy': '0.995547354', 'sz': '0.863793098', 'shell_width': '14.883555313', 'shell_depth': '8.845241326', 'ground_storey_height': '3.720360463', 'upper_storey_height': '3.096152272', 'storeys': '3', 'door_width': '2.021444411', 'door_height': '2.729790845', 'door_local_x': '0.000000000', 'threshold_x': '3878.143700562', 'threshold_z': '1412.794789734', 'outward_x': '0.606821112', 'outward_z': '-0.794838436'}
PROFILE=['Maison des registres des prêts de lampes de jardin', 'Maison des registres des prêts de lampes de jardin', 'occupants partagent lettres et herbier', 'maison_des_registres_des_prêts_de_lampes_de_jardin', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:ledgeropen:planter']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
