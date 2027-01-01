"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01092'
SCENE='E01092'
ROW={'origin': 'E01092', 'entrance_id': '101092', 'model': 'Cite8', 'sx': '1.247222229', 'sy': '0.987532556', 'sz': '1.187068982', 'shell_width': '20.753777889', 'shell_depth': '12.155586372', 'ground_storey_height': '3.781262157', 'upper_storey_height': '3.071226249', 'storeys': '2', 'door_width': '2.818722237', 'door_height': '2.707814269', 'door_local_x': '0.000000000', 'threshold_x': '1742.971449890', 'threshold_z': '1550.369085693', 'outward_x': '-0.495003786', 'outward_z': '-0.868890817'}
PROFILE=['Atelier des bandes de tissage de tentures de fête', 'Atelier des bandes de tissage de tentures de fête', 'occupants partagent formes et graphique', 'atelier_des_bandes_de_tissage_de_tentures_de_fête', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:weavepanel:measure']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
