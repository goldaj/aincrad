"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00442'
SCENE='E00442'
ROW={'origin': 'E00442', 'entrance_id': '100442', 'model': 'Cite5', 'sx': '1.030555557', 'sy': '0.939199746', 'sz': '1.055172405', 'shell_width': '17.148444467', 'shell_depth': '10.804965425', 'ground_storey_height': '3.509789450', 'upper_storey_height': '2.920911209', 'storeys': '3', 'door_width': '2.329055559', 'door_height': '2.575285703', 'door_local_x': '0.000000000', 'threshold_x': '2237.702250671', 'threshold_z': '1380.816177368', 'outward_x': '-0.586372359', 'outward_z': '0.810041639'}
PROFILE=['Salle des essais de flacons de bains textiles', 'Salle des essais de flacons de bains textiles', 'occupants partagent formes et effets', 'salle_des_essais_de_flacons_de_bains_textiles', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:bottle:weavepanel']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
