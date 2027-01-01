"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00624'
SCENE='E00624'
ROW={'origin': 'E00624', 'entrance_id': '100624', 'model': 'Cite11', 'sx': '0.931666683', 'sy': '0.955451965', 'sz': '1.259482733', 'shell_width': '15.502933603', 'shell_depth': '12.897103188', 'ground_storey_height': '3.431028008', 'upper_storey_height': '2.971455612', 'storeys': '3', 'door_width': '2.105566703', 'door_height': '2.619849289', 'door_local_x': '0.000000000', 'threshold_x': '1749.303274536', 'threshold_z': '1425.472307739', 'outward_x': '-0.591872513', 'outward_z': '-0.806031593'}
PROFILE=['Atelier des navettes à motif de cloche', 'Atelier des navettes à motif de cloche', 'occupants partagent formes et graphique', 'atelier_des_navettes_à_motif_de_cloche', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:shuttle:bell']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
