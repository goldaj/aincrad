"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02037'
SCENE='E02037'
ROW={'origin': 'E02037', 'entrance_id': '102037', 'model': 'Cite6', 'sx': '0.839444456', 'sy': '1.041090846', 'sz': '0.985344809', 'shell_width': '13.968355756', 'shell_depth': '10.089930843', 'ground_storey_height': '4.196637200', 'upper_storey_height': '3.237792531', 'storeys': '2', 'door_width': '1.897144472', 'door_height': '2.854671100', 'door_local_x': '0.000000000', 'threshold_x': '1815.484172821', 'threshold_z': '1759.097670288', 'outward_x': '-0.455078734', 'outward_z': '-0.890451203'}
PROFILE=['Foyer des gardes de quartier', 'Foyer des gardes de quartier', 'occupants partagent formes et lettres', 'foyer_des_gardes_de_quartier', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:candlestand:ledgeropen']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
