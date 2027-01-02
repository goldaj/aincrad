"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02758'
SCENE='E02758'
ROW={'origin': 'E02758', 'entrance_id': '102758', 'model': 'Cite3', 'sx': '1.255555545', 'sy': '1.009415150', 'sz': '0.887068959', 'shell_width': '20.892444274', 'shell_depth': '9.083586145', 'ground_storey_height': '3.624809803', 'upper_storey_height': '3.139281116', 'storeys': '3', 'door_width': '2.837555532', 'door_height': '2.767816340', 'door_local_x': '0.000000000', 'threshold_x': '3278.267053452', 'threshold_z': '1890.372822876', 'outward_x': '-0.192179423', 'outward_z': '-0.981359806'}
PROFILE=['Maison des cloches du jardin botanique', 'Maison des cloches du jardin botanique', 'occupants partagent formes et herbier', 'maison_des_cloches_du_jardin_botanique', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:bell:herbariumopen']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
