"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03817'
SCENE='E03817'
ROW={'origin': 'E03817', 'entrance_id': '103817', 'model': 'Cite7', 'sx': '1.411111095', 'sy': '1.059041977', 'sz': '0.966379281', 'shell_width': '23.480888619', 'shell_depth': '9.895723838', 'ground_storey_height': '3.803019739', 'upper_storey_height': '3.293620548', 'storeys': '3', 'door_width': '3.189111074', 'door_height': '2.903893101', 'door_local_x': '0.000000000', 'threshold_x': '2013.850881195', 'threshold_z': '2111.052769775', 'outward_x': '-0.442445208', 'outward_z': '-0.896795538'}
PROFILE=['Atelier des chandeliers de tables de repas', 'Atelier des chandeliers de tables de repas', 'occupants partagent formes et lettres', 'atelier_des_chandeliers_de_tables_de_repas', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:candlestand:breadboard']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
