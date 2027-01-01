"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02677'
SCENE='E02677'
ROW={'origin': 'E02677', 'entrance_id': '102677', 'model': 'Cite10', 'sx': '0.787777783', 'sy': '0.949959517', 'sz': '0.825862094', 'shell_width': '13.108622316', 'shell_depth': '8.456827844', 'ground_storey_height': '3.829286811', 'upper_storey_height': '2.954374096', 'storeys': '2', 'door_width': '1.780377790', 'door_height': '2.604788994', 'door_local_x': '0.000000000', 'threshold_x': '3358.981398926', 'threshold_z': '1883.940502625', 'outward_x': '0.234463502', 'outward_z': '0.972124923'}
PROFILE=['Cercle des calculateurs de mesures', 'Cercle des calculateurs de mesures', 'occupants partagent plans et volumes', 'cercle_des_calculateurs_de_mesures', 'plans', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:measure:ledgeropen']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
