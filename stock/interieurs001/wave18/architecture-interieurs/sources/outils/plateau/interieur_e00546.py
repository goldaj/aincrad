"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e00546'
SCENE='E00546'
ROW={'origin': 'E00546', 'entrance_id': '100546', 'model': 'Cite3', 'sx': '1.335555561', 'sy': '1.140121341', 'sz': '0.860344798', 'shell_width': '22.223644531', 'shell_depth': '8.809930734', 'ground_storey_height': '4.094175735', 'upper_storey_height': '3.545777370', 'storeys': '3', 'door_width': '3.018355567', 'door_height': '3.126212716', 'door_local_x': '0.000000000', 'threshold_x': '3692.883525162', 'threshold_z': '1411.314840393', 'outward_x': '-0.201248886', 'outward_z': '0.979540140'}
PROFILE=['Salle des maîtres de lecture', 'Salle des maîtres de lecture', 'école nocturne des lecteurs adultes', 'lecteurs_adultes', 'volumes', 'effets', 'lettres', '594739', '9b826b', '8a815f', 'e8e0d2', '44372c', 'chestdesk:bookrest:quillstand']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
