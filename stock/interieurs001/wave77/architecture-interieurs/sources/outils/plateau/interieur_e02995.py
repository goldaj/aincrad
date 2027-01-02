"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02995'
SCENE='E02995'
ROW={'origin': 'E02995', 'entrance_id': '102995', 'model': 'Cite7', 'sx': '1.143333340', 'sy': '0.958195269', 'sz': '1.000862043', 'shell_width': '19.025066781', 'shell_depth': '10.248827318', 'ground_storey_height': '3.440879211', 'upper_storey_height': '2.979987287', 'storeys': '3', 'door_width': '2.583933349', 'door_height': '2.627371428', 'door_local_x': '0.000000000', 'threshold_x': '1928.480125427', 'threshold_z': '1936.349669800', 'outward_x': '0.643990092', 'outward_z': '-0.765033831'}
PROFILE=['Atelier des carreaux pour allées de fleurs', 'Atelier des carreaux pour allées de fleurs', 'occupants partagent formes et herbier', 'atelier_des_carreaux_pour_allées_de_fleurs', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:tilemodel:rake']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
