"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03918'
SCENE='E03918'
ROW={'origin': 'E03918', 'entrance_id': '103918', 'model': 'Cite3', 'sx': '1.210555516', 'sy': '1.158700585', 'sz': '0.932758609', 'shell_width': '20.143643780', 'shell_depth': '9.551448153', 'ground_storey_height': '4.160893802', 'upper_storey_height': '3.603558820', 'storeys': '3', 'door_width': '2.735855465', 'door_height': '3.177157005', 'door_local_x': '0.000000000', 'threshold_x': '3216.406513748', 'threshold_z': '2131.076553955', 'outward_x': '0.250548981', 'outward_z': '-0.968103924'}
PROFILE=['Atelier des chandeliers de tables de fête de jardin nocturne', 'Atelier des chandeliers de tables de fête de jardin nocturne', 'occupants partagent formes et herbier', 'atelier_des_chandeliers_de_tables_de_fête_de_jardin_nocturne', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:candlestand:planter']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
