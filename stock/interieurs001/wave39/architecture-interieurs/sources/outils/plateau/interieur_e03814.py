"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03814'
SCENE='E03814'
ROW={'origin': 'E03814', 'entrance_id': '103814', 'model': 'Cite7', 'sx': '0.802777791', 'sy': '1.151809454', 'sz': '1.156034498', 'shell_width': '13.358222447', 'shell_depth': '11.837793260', 'ground_storey_height': '4.136147749', 'upper_storey_height': '3.582127402', 'storeys': '3', 'door_width': '1.814277808', 'door_height': '3.158261523', 'door_local_x': '0.000000000', 'threshold_x': '4045.298223419', 'threshold_z': '2108.875133667', 'outward_x': '0.219335383', 'outward_z': '-0.975649522'}
PROFILE=['Maison des miniatures de ponts', 'Maison des miniatures de ponts', 'occupants partagent formes et carte', 'maison_des_miniatures_de_ponts', 'formes', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:bridge:routeboard']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
