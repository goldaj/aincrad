"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02993'
SCENE='E02993'
ROW={'origin': 'E02993', 'entrance_id': '102993', 'model': 'Cite5', 'sx': '1.297222197', 'sy': '1.044524908', 'sz': '1.094827561', 'shell_width': '21.585777355', 'shell_depth': '11.211034227', 'ground_storey_height': '3.903389581', 'upper_storey_height': '3.248472464', 'storeys': '3', 'door_width': '2.931722165', 'door_height': '2.864087298', 'door_local_x': '0.000000000', 'threshold_x': '1864.848662415', 'threshold_z': '1944.140817566', 'outward_x': '-0.662097025', 'outward_z': '0.749418127'}
PROFILE=['Atelier des carreaux aux tracés de cartes', 'Atelier des carreaux aux tracés de cartes', 'occupants partagent formes et carte', 'atelier_des_carreaux_aux_tracés_de_cartes', 'formes', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:tilemodel:routeboard']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
