"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e04142'
SCENE='E04142'
ROW={'origin': 'E04142', 'entrance_id': '104142', 'model': 'Cite11', 'sx': '0.721666670', 'sy': '1.040960431', 'sz': '0.877586197', 'shell_width': '12.008533394', 'shell_depth': '8.986482662', 'ground_storey_height': '3.738088908', 'upper_storey_height': '3.237386941', 'storeys': '3', 'door_width': '1.630966675', 'door_height': '2.854313502', 'door_local_x': '0.000000000', 'threshold_x': '2473.526463470', 'threshold_z': '2170.087739258', 'outward_x': '0.546686682', 'outward_z': '-0.837337251'}
PROFILE=['Salle des petites lectures publiques', 'Salle des petites lectures publiques', 'voisins organisent lectures et échanges de lettres', 'lectures_publiques', 'volumes', 'effets', 'lettres', '735741', 'b18b5f', '6f728a', 'ded9ca', '59422f', 'lowcase:bookrest:quillstand']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
