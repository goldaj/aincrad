"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04283'
SCENE='E04283'
ROW={'origin': 'E04283', 'entrance_id': '104283', 'model': 'Cite0', 'sx': '0.730000013', 'sy': '1.004847407', 'sz': '1.147413806', 'shell_width': '12.147200214', 'shell_depth': '11.749517370', 'ground_storey_height': '3.847560723', 'upper_storey_height': '3.125075437', 'storeys': '2', 'door_width': '1.649800029', 'door_height': '2.755291591', 'door_local_x': '0.000000000', 'threshold_x': '813.659408569', 'threshold_z': '2194.278680725', 'outward_x': '0.604181940', 'outward_z': '-0.796846399'}
PROFILE=['Atelier des chandeliers de tables de bibliothèque', 'Atelier des chandeliers de tables de bibliothèque', 'occupants partagent formes et lettres', 'atelier_des_chandeliers_de_tables_de_bibliothèque', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:candlestand:quillstand']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
