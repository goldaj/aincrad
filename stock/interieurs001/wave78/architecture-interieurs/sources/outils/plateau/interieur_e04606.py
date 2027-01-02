"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04606'
SCENE='E04606'
ROW={'origin': 'E04606', 'entrance_id': '104606', 'model': 'Cite1', 'sx': '0.778333341', 'sy': '0.991839349', 'sz': '0.981034474', 'shell_width': '12.951466798', 'shell_depth': '10.045793011', 'ground_storey_height': '3.706503648', 'upper_storey_height': '3.084620376', 'storeys': '3', 'door_width': '1.759033351', 'door_height': '2.719623496', 'door_local_x': '0.000000000', 'threshold_x': '1811.004043427', 'threshold_z': '2256.386143188', 'outward_x': '0.375092013', 'outward_z': '0.926987584'}
PROFILE=['Atelier des écritoires pour petites pièces tissées', 'Atelier des écritoires pour petites pièces tissées', 'occupants partagent lettres et formes', 'atelier_des_écritoires_pour_petites_pièces_tissées', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:writingcase:weavepanel']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
