"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04252'
SCENE='E04252'
ROW={'origin': 'E04252', 'entrance_id': '104252', 'model': 'Cite1', 'sx': '1.108333352', 'sy': '0.976456702', 'sz': '0.982758614', 'shell_width': '18.442666979', 'shell_depth': '10.063448205', 'ground_storey_height': '3.649018694', 'upper_storey_height': '3.036780342', 'storeys': '3', 'door_width': '2.504833376', 'door_height': '2.677444276', 'door_local_x': '0.000000000', 'threshold_x': '4372.324148407', 'threshold_z': '2198.278623962', 'outward_x': '-0.313163802', 'outward_z': '0.949699128'}
PROFILE=['Salle des traces de chemin', 'Salle des traces de chemin', 'occupants partagent carte et graphique', 'salle_des_traces_de_chemin', 'carte', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:bridge:tilemodel']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
