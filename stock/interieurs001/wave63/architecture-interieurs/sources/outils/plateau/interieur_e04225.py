"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04225'
SCENE='E04225'
ROW={'origin': 'E04225', 'entrance_id': '104225', 'model': 'Cite8', 'sx': '1.356111099', 'sy': '0.983924329', 'sz': '1.056896556', 'shell_width': '22.565688680', 'shell_depth': '10.822620734', 'ground_storey_height': '3.767446257', 'upper_storey_height': '3.060004664', 'storeys': '2', 'door_width': '3.064811083', 'door_height': '2.697920511', 'door_local_x': '0.000000000', 'threshold_x': '2492.117469482', 'threshold_z': '2183.368845215', 'outward_x': '0.601954429', 'outward_z': '-0.798530441'}
PROFILE=['Atelier des chandeliers de tables de fête de marché', 'Atelier des chandeliers de tables de fête de marché', 'occupants partagent formes et lettres', 'atelier_des_chandeliers_de_tables_de_fête_de_marché', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:candlestand:breadboard']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
