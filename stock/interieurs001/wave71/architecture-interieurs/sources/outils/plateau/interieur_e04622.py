"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04622'
SCENE='E04622'
ROW={'origin': 'E04622', 'entrance_id': '104622', 'model': 'Cite0', 'sx': '1.348888837', 'sy': '1.045702338', 'sz': '0.990517251', 'shell_width': '22.445510253', 'shell_depth': '10.142896648', 'ground_storey_height': '4.003994253', 'upper_storey_height': '3.252134272', 'storeys': '2', 'door_width': '3.048488772', 'door_height': '2.867315811', 'door_local_x': '0.000000000', 'threshold_x': '4307.678292542', 'threshold_z': '2249.474398193', 'outward_x': '0.301371558', 'outward_z': '-0.953506782'}
PROFILE=['Maison des plantes près des fenêtres de repos', 'Maison des plantes près des fenêtres de repos', 'occupants partagent herbier et effets', 'maison_des_plantes_près_des_fenêtres_de_repos', 'herbier', 'effets', 'effets', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:planter:candlestand']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
