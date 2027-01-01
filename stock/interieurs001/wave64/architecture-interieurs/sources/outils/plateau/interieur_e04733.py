"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04733'
SCENE='E04733'
ROW={'origin': 'E04733', 'entrance_id': '104733', 'model': 'Cite8', 'sx': '1.134444473', 'sy': '0.995708942', 'sz': '1.197413779', 'shell_width': '18.877156037', 'shell_depth': '12.261517100', 'ground_storey_height': '3.812569541', 'upper_storey_height': '3.096654811', 'storeys': '2', 'door_width': '2.563844510', 'door_height': '2.730233920', 'door_local_x': '0.000000000', 'threshold_x': '3437.960125427', 'threshold_z': '2275.983386841', 'outward_x': '-0.678544379', 'outward_z': '0.734559410'}
PROFILE=['Atelier des chandeliers de tables de fête de printemps', 'Atelier des chandeliers de tables de fête de printemps', 'occupants partagent formes et herbier', 'atelier_des_chandeliers_de_tables_de_fête_de_printemps', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:candlestand:planter']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
