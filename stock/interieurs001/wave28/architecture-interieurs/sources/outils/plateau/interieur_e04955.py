"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04955'
SCENE='E04955'
ROW={'origin': 'E04955', 'entrance_id': '104955', 'model': 'Cite7', 'sx': '1.183888914', 'sy': '1.061131716', 'sz': '1.004310336', 'shell_width': '19.699911525', 'shell_depth': '10.284137836', 'ground_storey_height': '3.810523991', 'upper_storey_height': '3.300119636', 'storeys': '3', 'door_width': '2.675588945', 'door_height': '2.909623165', 'door_local_x': '0.000000000', 'threshold_x': '1052.627384033', 'threshold_z': '2312.704845886', 'outward_x': '-0.552809937', 'outward_z': '0.833307370'}
PROFILE=['Atelier des motifs de carreaux', 'Atelier des motifs de carreaux', 'occupants partagent graphique et formes', 'atelier_des_motifs_de_carreaux', 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:tilemodel:measure']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
