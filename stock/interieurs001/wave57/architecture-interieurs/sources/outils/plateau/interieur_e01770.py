"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01770'
SCENE='E01770'
ROW={'origin': 'E01770', 'entrance_id': '101770', 'model': 'Cite8', 'sx': '0.994999974', 'sy': '0.973974586', 'sz': '1.161206938', 'shell_width': '16.556799573', 'shell_depth': '11.890759046', 'ground_storey_height': '3.729348688', 'upper_storey_height': '3.029060961', 'storeys': '2', 'door_width': '2.248699942', 'door_height': '2.670638314', 'door_local_x': '0.000000000', 'threshold_x': '3696.294156189', 'threshold_z': '1699.278308105', 'outward_x': '0.370719544', 'outward_z': '-0.928744862'}
PROFILE=['Maison des copistes de chants à la veillée', 'Maison des copistes de chants à la veillée', 'occupants partagent lettres et formes', 'maison_des_copistes_de_chants_à_la_veillée', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:writingcase:bell']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
