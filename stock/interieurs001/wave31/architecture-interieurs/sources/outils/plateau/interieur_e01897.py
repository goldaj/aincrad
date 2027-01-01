"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01897'
SCENE='E01897'
ROW={'origin': 'E01897', 'entrance_id': '101897', 'model': 'Cite10', 'sx': '0.991666652', 'sy': '0.929635167', 'sz': '0.969827624', 'shell_width': '16.501333095', 'shell_depth': '9.931034865', 'ground_storey_height': '3.747359359', 'upper_storey_height': '2.891165370', 'storeys': '2', 'door_width': '2.241166634', 'door_height': '2.549059628', 'door_local_x': '0.000000000', 'threshold_x': '2599.005454102', 'threshold_z': '1727.764773865', 'outward_x': '-0.625242675', 'outward_z': '-0.780430392'}
PROFILE=['Atelier des notes de maquettes', 'Atelier des notes de maquettes', 'occupants partagent volumes et maquette', 'atelier_des_notes_de_maquettes', 'volumes', 'effets', 'maquette', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:ledgeropen:modelarch']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
