"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0227'
SCENE='L0227'
ROW={'origin': 'L0227', 'entrance_id': '300227', 'model': 'Logette1', 'sx': '1.284009809', 'sy': '0.973999977', 'sz': '1.295295976', 'shell_width': '11.977243499', 'shell_depth': '8.165545835', 'ground_storey_height': '3.943725907', 'upper_storey_height': '3.224913924', 'storeys': '2', 'door_width': '2.370282107', 'door_height': '2.802197934', 'door_local_x': '-3.861017496', 'threshold_x': '3297.655682314', 'threshold_z': '3665.442561573', 'outward_x': '0.707106920', 'outward_z': '-0.707106642'}
PROFILE=['Logette : Clochettes de porte', 'Clochettes de porte', 'artisan voisin spécialisé en clochettes de porte', 'bell', 'formes', 'réserve', 'cordes', '50785c', '67a67b', '8d6295', 'b6e3c7', '755c54', 'atelier']
INDEX=8
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
