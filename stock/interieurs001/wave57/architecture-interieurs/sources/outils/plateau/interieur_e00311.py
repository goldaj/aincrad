"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00311'
SCENE='E00311'
ROW={'origin': 'E00311', 'entrance_id': '100311', 'model': 'Cite0', 'sx': '0.987222235', 'sy': '1.081014514', 'sz': '1.080172409', 'shell_width': '16.427377983', 'shell_depth': '11.060965471', 'ground_storey_height': '4.139204574', 'upper_storey_height': '3.361955138', 'storeys': '2', 'door_width': '2.231122250', 'door_height': '2.964141797', 'door_local_x': '0.000000000', 'threshold_x': '1954.970174255', 'threshold_z': '1337.353098755', 'outward_x': '0.562372070', 'outward_z': '0.826884305'}
PROFILE=['Maison des registres des échantillons de bois', 'Maison des registres des échantillons de bois', 'occupants partagent lettres et formes', 'maison_des_registres_des_échantillons_de_bois', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:ledgeropen:moulding']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
