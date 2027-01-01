"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03718'
SCENE='E03718'
ROW={'origin': 'E03718', 'entrance_id': '103718', 'model': 'Cite3', 'sx': '1.177222187', 'sy': '0.940367222', 'sz': '0.915517247', 'shell_width': '19.588977193', 'shell_depth': '9.374896605', 'ground_storey_height': '3.376858694', 'upper_storey_height': '2.924542060', 'storeys': '3', 'door_width': '2.660522143', 'door_height': '2.578486922', 'door_local_x': '0.000000000', 'threshold_x': '2004.880226746', 'threshold_z': '2091.795505981', 'outward_x': '-0.516234443', 'outward_z': '-0.856447313'}
PROFILE=['Atelier des cadres de clochettes de porte', 'Atelier des cadres de clochettes de porte', 'occupants partagent lettres et formes', 'atelier_des_cadres_de_clochettes_de_porte', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:rack:bell']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
