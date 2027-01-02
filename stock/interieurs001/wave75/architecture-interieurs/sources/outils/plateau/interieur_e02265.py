"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02265'
SCENE='E02265'
ROW={'origin': 'E02265', 'entrance_id': '102265', 'model': 'Cite5', 'sx': '0.942222220', 'sy': '0.985618830', 'sz': '1.082758596', 'shell_width': '15.678577742', 'shell_depth': '11.087448019', 'ground_storey_height': '3.683257567', 'upper_storey_height': '3.065274560', 'storeys': '3', 'door_width': '2.129422217', 'door_height': '2.702566831', 'door_local_x': '0.000000000', 'threshold_x': '1311.742403564', 'threshold_z': '1800.074689636', 'outward_x': '0.689493142', 'outward_z': '-0.724292211'}
PROFILE=['Atelier des carreaux pour allées de jardin', 'Atelier des carreaux pour allées de jardin', 'occupants partagent formes et herbier', 'atelier_des_carreaux_pour_allées_de_jardin', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:tilemodel:rake']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
