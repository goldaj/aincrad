"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e02023'
SCENE='E02023'
ROW={'origin': 'E02023', 'entrance_id': '102023', 'model': 'Cite11', 'sx': '1.286666673', 'sy': '1.025262713', 'sz': '0.969827581', 'shell_width': '21.410133447', 'shell_depth': '9.931034426', 'ground_storey_height': '3.681718404', 'upper_storey_height': '3.188567039', 'storeys': '3', 'door_width': '2.907866682', 'door_height': '2.811270360', 'door_local_x': '0.000000000', 'threshold_x': '3721.974825745', 'threshold_z': '1755.211502075', 'outward_x': '0.431928345', 'outward_z': '-0.901907925'}
PROFILE=['Atelier des miniatures en carreaux', 'Atelier des miniatures en carreaux', 'artisans préparent motifs civils et échantillons', 'miniatures_carreaux', 'maquette', 'effets', 'formes', '594739', '9b826b', '8b6656', 'e3dac6', '44372c', 'lowcase:modelarch:tilemodel']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
