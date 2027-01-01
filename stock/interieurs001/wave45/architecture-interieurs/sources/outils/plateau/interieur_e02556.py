"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02556'
SCENE='E02556'
ROW={'origin': 'E02556', 'entrance_id': '102556', 'model': 'Cite4', 'sx': '1.256666674', 'sy': '1.023071408', 'sz': '1.017241369', 'shell_width': '20.910933463', 'shell_depth': '10.416551617', 'ground_storey_height': '3.917340422', 'upper_storey_height': '3.181752080', 'storeys': '2', 'door_width': '2.840066684', 'door_height': '2.805261801', 'door_local_x': '0.000000000', 'threshold_x': '4199.724426880', 'threshold_z': '1862.697178345', 'outward_x': '-0.365851576', 'outward_z': '0.930673210'}
PROFILE=['Atelier des motifs de coussins', 'Atelier des motifs de coussins', 'occupants partagent graphique et formes', 'atelier_des_motifs_de_coussins', 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:weavepanel:tilemodel']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
