"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01531'
SCENE='E01531'
ROW={'origin': 'E01531', 'entrance_id': '101531', 'model': 'Cite8', 'sx': '1.386666699', 'sy': '0.988482594', 'sz': '1.118103454', 'shell_width': '23.074133876', 'shell_depth': '11.449379368', 'ground_storey_height': '3.784899854', 'upper_storey_height': '3.074180869', 'storeys': '2', 'door_width': '3.133866740', 'door_height': '2.710419274', 'door_local_x': '0.000000000', 'threshold_x': '1503.698426208', 'threshold_z': '1664.376629944', 'outward_x': '-0.658820755', 'outward_z': '0.752299949'}
PROFILE=['Atelier des trames de motifs', 'Atelier des trames de motifs', 'occupants partagent graphique et formes', 'atelier_des_trames_de_motifs', 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:weavepanel:tilemodel']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
