"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04525'
SCENE='E04525'
ROW={'origin': 'E04525', 'entrance_id': '104525', 'model': 'Cite1', 'sx': '1.227777778', 'sy': '0.946234763', 'sz': '1.099137915', 'shell_width': '20.430222228', 'shell_depth': '11.255172255', 'ground_storey_height': '3.536079308', 'upper_storey_height': '2.942790112', 'storeys': '3', 'door_width': '2.774777779', 'door_height': '2.594575719', 'door_local_x': '0.000000000', 'threshold_x': '3269.125252991', 'threshold_z': '2244.062111816', 'outward_x': '-0.247844536', 'outward_z': '0.968799817'}
PROFILE=['Maison des nettoyeurs de verrerie', 'Maison des nettoyeurs de verrerie', 'occupants partagent formes et lettres', 'maison_des_nettoyeurs_de_verrerie', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:duster:bottle']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
