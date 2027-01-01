"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04136'
SCENE='E04136'
ROW={'origin': 'E04136', 'entrance_id': '104136', 'model': 'Cite1', 'sx': '0.978888882', 'sy': '1.087000847', 'sz': '1.114655133', 'shell_width': '16.288711003', 'shell_depth': '11.414068558', 'ground_storey_height': '4.062122165', 'upper_storey_height': '3.380572634', 'storeys': '3', 'door_width': '2.212288874', 'door_height': '2.980556322', 'door_local_x': '0.000000000', 'threshold_x': '4227.089611053', 'threshold_z': '2167.718104248', 'outward_x': '0.387193771', 'outward_z': '-0.921998364'}
PROFILE=['Salle des notes de métiers', 'Salle des notes de métiers', 'occupants partagent volumes et formes', 'notes_de_métiers', 'volumes', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:ledgeropen:measure']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
