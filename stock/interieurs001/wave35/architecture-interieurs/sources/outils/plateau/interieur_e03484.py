"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03484'
SCENE='E03484'
ROW={'origin': 'E03484', 'entrance_id': '103484', 'model': 'Cite7', 'sx': '1.145555527', 'sy': '1.128668427', 'sz': '0.849137925', 'shell_width': '19.062043967', 'shell_depth': '8.695172349', 'ground_storey_height': '4.053048323', 'upper_storey_height': '3.510158809', 'storeys': '3', 'door_width': '2.588955491', 'door_height': '3.094808828', 'door_local_x': '0.000000000', 'threshold_x': '812.298212128', 'threshold_z': '2034.436151123', 'outward_x': '-0.559337580', 'outward_z': '-0.828939969'}
PROFILE=['Maison des dessins de pots', 'Maison des dessins de pots', 'occupants partagent graphique et formes', 'maison_des_dessins_de_pots', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:bottle:slate']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
