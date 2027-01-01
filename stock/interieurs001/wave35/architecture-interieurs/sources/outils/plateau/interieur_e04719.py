"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04719'
SCENE='E04719'
ROW={'origin': 'E04719', 'entrance_id': '104719', 'model': 'Cite7', 'sx': '1.403888859', 'sy': '1.160095572', 'sz': '1.228448284', 'shell_width': '23.360710609', 'shell_depth': '12.579310432', 'ground_storey_height': '4.165903201', 'upper_storey_height': '3.607897230', 'storeys': '3', 'door_width': '3.172788821', 'door_height': '3.180982060', 'door_local_x': '0.000000000', 'threshold_x': '5000.887818604', 'threshold_z': '2264.481134949', 'outward_x': '-0.666532500', 'outward_z': '-0.745475973'}
PROFILE=['Salle des recettes illustrées', 'Salle des recettes illustrées', 'occupants partagent tasses et graphique', 'salle_des_recettes_illustrées', 'tasses', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:breadboard:slate']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
