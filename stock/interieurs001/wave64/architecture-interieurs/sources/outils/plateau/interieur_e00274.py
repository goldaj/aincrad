"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00274'
SCENE='E00274'
ROW={'origin': 'E00274', 'entrance_id': '100274', 'model': 'Cite0', 'sx': '1.410555531', 'sy': '0.959845185', 'sz': '1.024999991', 'shell_width': '23.471644030', 'shell_depth': '10.495999910', 'ground_storey_height': '3.675247214', 'upper_storey_height': '2.985118526', 'storeys': '2', 'door_width': '3.187855499', 'door_height': '2.631895498', 'door_local_x': '0.000000000', 'threshold_x': '2539.965848999', 'threshold_z': '1324.189750061', 'outward_x': '-0.511443075', 'outward_z': '0.859317160'}
PROFILE=['Maison des registres des prêts de matériel de jardin', 'Maison des registres des prêts de matériel de jardin', 'occupants partagent lettres et herbier', 'maison_des_registres_des_prêts_de_matériel_de_jardin', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:ledgeropen:planter']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
