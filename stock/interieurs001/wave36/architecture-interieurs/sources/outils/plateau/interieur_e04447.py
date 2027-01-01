"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04447'
SCENE='E04447'
ROW={'origin': 'E04447', 'entrance_id': '104447', 'model': 'Cite0', 'sx': '0.750000013', 'sy': '1.079617620', 'sz': '0.967241360', 'shell_width': '12.480000210', 'shell_depth': '9.904551527', 'ground_storey_height': '4.133855865', 'upper_storey_height': '3.357610797', 'storeys': '2', 'door_width': '1.695000029', 'door_height': '2.960311513', 'door_local_x': '0.000000000', 'threshold_x': '773.452808838', 'threshold_z': '2230.300740051', 'outward_x': '-0.580987086', 'outward_z': '0.813912775'}
PROFILE=['Salle des modèles de porches', 'Salle des modèles de porches', 'occupants partagent maquette et graphique', 'salle_des_modèles_de_porches', 'maquette', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:modelarch:slate']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
