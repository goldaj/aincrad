"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e01168'
SCENE='E01168'
ROW={'origin': 'E01168', 'entrance_id': '101168', 'model': 'Cite11', 'sx': '1.441111112', 'sy': '0.970775068', 'sz': '0.918965523', 'shell_width': '23.980088897', 'shell_depth': '9.410206960', 'ground_storey_height': '3.486053268', 'upper_storey_height': '3.019110461', 'storeys': '3', 'door_width': '3.256911112', 'door_height': '2.661865236', 'door_local_x': '0.000000000', 'threshold_x': '2962.879073486', 'threshold_z': '1571.938990479', 'outward_x': '-0.291370102', 'outward_z': '-0.956610403'}
PROFILE=['Salle des petites scènes illustrées', 'Salle des petites scènes illustrées', 'lecteurs composent illustrations de contes', 'scenes_illustrees', 'graphique', 'effets', 'manuscrit', '735741', 'b18b5f', '6f728a', 'e3dac6', '59422f', 'framed:pigmenttray:slate']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
