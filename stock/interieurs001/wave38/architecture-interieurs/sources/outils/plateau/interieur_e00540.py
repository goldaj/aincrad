"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00540'
SCENE='E00540'
ROW={'origin': 'E00540', 'entrance_id': '100540', 'model': 'Cite10', 'sx': '1.013333368', 'sy': '0.997061074', 'sz': '0.874137914', 'shell_width': '16.861867249', 'shell_depth': '8.951172241', 'ground_storey_height': '4.019153188', 'upper_storey_height': '3.100859939', 'storeys': '2', 'door_width': '2.290133412', 'door_height': '2.733941464', 'door_local_x': '0.000000000', 'threshold_x': '3413.954534607', 'threshold_z': '1408.970478821', 'outward_x': '-0.600001431', 'outward_z': '0.799998927'}
PROFILE=['Atelier des toupies en bois peint', 'Atelier des toupies en bois peint', 'occupants partagent jetons et graphique', 'atelier_des_toupies_en_bois_peint', 'jetons', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:top:pigmenttray']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
