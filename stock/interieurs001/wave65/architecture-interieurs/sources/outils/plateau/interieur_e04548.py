"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04548'
SCENE='E04548'
ROW={'origin': 'E04548', 'entrance_id': '104548', 'model': 'Cite5', 'sx': '1.233333310', 'sy': '1.013234854', 'sz': '1.145689629', 'shell_width': '20.522666283', 'shell_depth': '11.731861799', 'ground_storey_height': '3.786458648', 'upper_storey_height': '3.151160395', 'storeys': '3', 'door_width': '2.787333281', 'door_height': '2.778289969', 'door_local_x': '0.000000000', 'threshold_x': '2774.821194763', 'threshold_z': '2238.340936584', 'outward_x': '-0.627147744', 'outward_z': '-0.778900319'}
PROFILE=['Maison des nettoyeurs de coffres de fête de jardin nocturne', 'Maison des nettoyeurs de coffres de fête de jardin nocturne', 'occupants partagent formes et herbier', 'maison_des_nettoyeurs_de_coffres_de_fête_de_jardin_nocturne', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:duster:planter']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
