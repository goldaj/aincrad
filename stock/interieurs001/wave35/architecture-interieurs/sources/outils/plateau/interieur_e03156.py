"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03156'
SCENE='E03156'
ROW={'origin': 'E03156', 'entrance_id': '103156', 'model': 'Cite2', 'sx': '0.906666683', 'sy': '1.000893950', 'sz': '0.921551722', 'shell_width': '15.086933597', 'shell_depth': '9.436689638', 'ground_storey_height': '4.034603514', 'upper_storey_height': '3.112780186', 'storeys': '2', 'door_width': '2.049066702', 'door_height': '2.744451212', 'door_local_x': '0.000000000', 'threshold_x': '4790.378664551', 'threshold_z': '1968.803298645', 'outward_x': '-0.095672019', 'outward_z': '-0.995412912'}
PROFILE=['Atelier des motifs de rideaux', 'Atelier des motifs de rideaux', 'occupants partagent textile et graphique', 'atelier_des_motifs_de_rideaux', 'textile', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:weavepanel:slate']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
