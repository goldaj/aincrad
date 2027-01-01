"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00382'
SCENE='E00382'
ROW={'origin': 'E00382', 'entrance_id': '100382', 'model': 'Cite1', 'sx': '0.692777800', 'sy': '1.069414139', 'sz': '0.828448261', 'shell_width': '11.527822599', 'shell_depth': '8.483310193', 'ground_storey_height': '3.996400637', 'upper_storey_height': '3.325877972', 'storeys': '3', 'door_width': '1.565677829', 'door_height': '2.932333569', 'door_local_x': '0.000000000', 'threshold_x': '2652.934470673', 'threshold_z': '1352.721688232', 'outward_x': '-0.468084045', 'outward_z': '-0.883683952'}
PROFILE=['Atelier des clochettes décorées', 'Atelier des clochettes décorées', 'occupants partagent graphique et formes', 'atelier_des_clochettes_décorées', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:bell:tilemodel']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
