"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02720'
SCENE='E02720'
ROW={'origin': 'E02720', 'entrance_id': '102720', 'model': 'Cite0', 'sx': '1.364999947', 'sy': '1.003956676', 'sz': '1.195689668', 'shell_width': '22.713599116', 'shell_depth': '12.243862197', 'ground_storey_height': '3.844150111', 'upper_storey_height': '3.122305261', 'storeys': '2', 'door_width': '3.084899880', 'door_height': '2.752849204', 'door_local_x': '0.000000000', 'threshold_x': '3787.747958679', 'threshold_z': '1881.850765381', 'outward_x': '0.429250442', 'outward_z': '-0.903185506'}
PROFILE=['Foyer des fabricants de coffrets', 'Foyer des fabricants de coffrets', 'occupants partagent formes et graphique', 'foyer_des_fabricants_de_coffrets', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:memorybox:modelarch']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
