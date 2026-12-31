"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e03222'
SCENE='E03222'
ROW={'origin': 'E03222', 'entrance_id': '103222', 'model': 'Cite9', 'sx': '1.396111112', 'sy': '1.080201030', 'sz': '1.053448252', 'shell_width': '23.231288908', 'shell_depth': '10.787310102', 'ground_storey_height': '4.036711248', 'upper_storey_height': '3.359425203', 'storeys': '3', 'door_width': '3.155211114', 'door_height': '2.961911224', 'door_local_x': '0.000000000', 'threshold_x': '865.232212524', 'threshold_z': '1989.460419922', 'outward_x': '0.601117856', 'outward_z': '0.799160386'}
PROFILE=['Maison des cahiers de rêves de voyages', 'Rêves de voyages', 'lecteurs de carnets imaginaires', 'reve_cahiers', 'volumes', 'assises', 'maquette', '495273', '6a6cba', '825761', 'b4afde', '577559', 'cabinet']
INDEX=17
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
