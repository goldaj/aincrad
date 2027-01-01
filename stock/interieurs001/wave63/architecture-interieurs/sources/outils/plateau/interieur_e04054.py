"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04054'
SCENE='E04054'
ROW={'origin': 'E04054', 'entrance_id': '104054', 'model': 'Cite9', 'sx': '0.768888879', 'sy': '1.017453671', 'sz': '0.948275866', 'shell_width': '12.794310945', 'shell_depth': '9.710344867', 'ground_storey_height': '3.802224367', 'upper_storey_height': '3.164280915', 'storeys': '3', 'door_width': '1.737688866', 'door_height': '2.789857965', 'door_local_x': '0.000000000', 'threshold_x': '4844.462486420', 'threshold_z': '2163.407616577', 'outward_x': '0.498941582', 'outward_z': '0.866635620'}
PROFILE=['Atelier des supports de notices de fête de marché', 'Atelier des supports de notices de fête de marché', 'occupants partagent lettres et formes', 'atelier_des_supports_de_notices_de_fête_de_marché', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:rack:breadboard']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
