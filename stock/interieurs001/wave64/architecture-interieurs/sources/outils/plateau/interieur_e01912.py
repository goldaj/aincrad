"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01912'
SCENE='E01912'
ROW={'origin': 'E01912', 'entrance_id': '101912', 'model': 'Cite4', 'sx': '1.428888918', 'sy': '1.003686309', 'sz': '1.137931046', 'shell_width': '23.776711600', 'shell_depth': '11.652413907', 'ground_storey_height': '3.843114877', 'upper_storey_height': '3.121464421', 'storeys': '2', 'door_width': '3.229288955', 'door_height': '2.752107859', 'door_local_x': '0.000000000', 'threshold_x': '4056.845396729', 'threshold_z': '1731.657628784', 'outward_x': '0.632570159', 'outward_z': '-0.774503063'}
PROFILE=['Maison des copistes de récits de métiers de marché', 'Maison des copistes de récits de métiers de marché', 'occupants partagent lettres et formes', 'maison_des_copistes_de_récits_de_métiers_de_marché', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:writingcase:breadboard']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
