"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04330'
SCENE='E04330'
ROW={'origin': 'E04330', 'entrance_id': '104330', 'model': 'Cite8', 'sx': '1.385555606', 'sy': '1.069644570', 'sz': '1.062930987', 'shell_width': '23.055645279', 'shell_depth': '10.884413304', 'ground_storey_height': '4.095669060', 'upper_storey_height': '3.326594614', 'storeys': '2', 'door_width': '3.131355669', 'door_height': '2.932965412', 'door_local_x': '0.000000000', 'threshold_x': '1265.593481903', 'threshold_z': '2202.159561768', 'outward_x': '0.338737906', 'outward_z': '-0.940880774'}
PROFILE=['Salle des formes d architecture', 'Salle des formes d architecture', 'apprentis expérimentent motifs civils', 'formes_architecture', 'maquette', 'effets', 'formes', '574b41', '988776', '6f728a', 'e8e0d2', '463b33', 'pairedplinth:modelarch:tilemodel']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
