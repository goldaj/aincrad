"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00524'
SCENE='E00524'
ROW={'origin': 'E00524', 'entrance_id': '100524', 'model': 'Cite0', 'sx': '0.982777799', 'sy': '1.063337088', 'sz': '1.048275873', 'shell_width': '16.353422577', 'shell_depth': '10.734344936', 'ground_storey_height': '4.071517709', 'upper_storey_height': '3.306978343', 'storeys': '2', 'door_width': '2.221077826', 'door_height': '2.915670294', 'door_local_x': '0.000000000', 'threshold_x': '2673.441476746', 'threshold_z': '1396.951940613', 'outward_x': '-0.476698551', 'outward_z': '-0.879066830'}
PROFILE=['Maison des registres des prêts de tissage', 'Maison des registres des prêts de tissage', 'occupants partagent lettres et formes', 'maison_des_registres_des_prêts_de_tissage', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:ledgeropen:loom']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
