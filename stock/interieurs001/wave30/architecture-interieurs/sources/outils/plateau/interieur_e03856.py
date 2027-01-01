"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03856'
SCENE='E03856'
ROW={'origin': 'E03856', 'entrance_id': '103856', 'model': 'Cite9', 'sx': '1.383333368', 'sy': '1.011368036', 'sz': '0.939655198', 'shell_width': '23.018667242', 'shell_depth': '9.622069232', 'ground_storey_height': '3.779482352', 'upper_storey_height': '3.145354593', 'storeys': '3', 'door_width': '3.126333411', 'door_height': '2.773171155', 'door_local_x': '0.000000000', 'threshold_x': '4444.759542847', 'threshold_z': '2128.238311157', 'outward_x': '-0.390891775', 'outward_z': '0.920436647'}
PROFILE=['Atelier des motifs de carreaux', 'Atelier des motifs de carreaux', 'occupants partagent graphique et formes', 'atelier_des_motifs_de_carreaux', 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:tilemodel:measure']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
