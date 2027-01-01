"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00240'
SCENE='E00240'
ROW={'origin': 'E00240', 'entrance_id': '100240', 'model': 'Cite2', 'sx': '1.223888859', 'sy': '1.038804650', 'sz': '1.018103472', 'shell_width': '20.365510615', 'shell_depth': '10.425379554', 'ground_storey_height': '4.187421545', 'upper_storey_height': '3.230682462', 'storeys': '2', 'door_width': '2.765988822', 'door_height': '2.848402351', 'door_local_x': '0.000000000', 'threshold_x': '2225.037824402', 'threshold_z': '1303.707696228', 'outward_x': '0.567412699', 'outward_z': '-0.823433561'}
PROFILE=['Maison des jeux de clochettes', 'Maison des jeux de clochettes', 'occupants partagent jetons et formes', 'maison_des_jeux_de_clochettes', 'jetons', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:bell:top']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
