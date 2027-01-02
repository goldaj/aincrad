"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03118'
SCENE='E03118'
ROW={'origin': 'E03118', 'entrance_id': '103118', 'model': 'Cite11', 'sx': '0.729999981', 'sy': '1.045058131', 'sz': '0.821551730', 'shell_width': '12.147199690', 'shell_depth': '8.412689710', 'ground_storey_height': '3.752803749', 'upper_storey_height': '3.250130788', 'storeys': '3', 'door_width': '1.649799958', 'door_height': '2.865549396', 'door_local_x': '0.000000000', 'threshold_x': '2378.820477295', 'threshold_z': '1968.528695374', 'outward_x': '-0.565686836', 'outward_z': '0.824620157'}
PROFILE=['Atelier des chandeliers à motifs de draperie', 'Atelier des chandeliers à motifs de draperie', 'occupants partagent formes et graphique', 'atelier_des_chandeliers_à_motifs_de_draperie', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:candlestand:weavepanel']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
