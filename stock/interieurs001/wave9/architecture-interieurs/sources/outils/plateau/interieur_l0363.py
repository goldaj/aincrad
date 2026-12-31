"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0363'
SCENE='L0363'
ROW={'origin': 'L0363', 'entrance_id': '300363', 'model': 'Logette1', 'sx': '1.261138911', 'sy': '0.986699998', 'sz': '1.250059129', 'shell_width': '11.763903765', 'shell_depth': '7.880372747', 'ground_storey_height': '3.995148293', 'upper_storey_height': '3.266963695', 'storeys': '2', 'door_width': '2.328062430', 'door_height': '2.838735895', 'door_local_x': '-3.792244706', 'threshold_x': '3022.662048438', 'threshold_z': '4613.592475328', 'outward_x': '0.638633642', 'outward_z': '-0.769510930'}
PROFILE=['Logette : Maquettes de ponts', 'Maquettes de ponts', 'artisan voisin spécialisé en maquettes de ponts', 'bridge', 'maquette', 'réserve', 'plans', '6f4a60', 'b57098', '5e8a5b', 'e3b6cd', '546b75', 'atelier']
INDEX=22
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
