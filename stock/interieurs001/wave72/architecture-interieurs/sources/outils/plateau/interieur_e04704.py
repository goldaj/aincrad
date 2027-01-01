"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04704'
SCENE='E04704'
ROW={'origin': 'E04704', 'entrance_id': '104704', 'model': 'Cite1', 'sx': '1.074444457', 'sy': '1.064193130', 'sz': '0.922413769', 'shell_width': '17.878755760', 'shell_depth': '9.445516995', 'ground_storey_height': '3.976889725', 'upper_storey_height': '3.309640633', 'storeys': '3', 'door_width': '2.428244472', 'door_height': '2.918017561', 'door_local_x': '0.000000000', 'threshold_x': '4825.433274078', 'threshold_z': '2262.813663330', 'outward_x': '-0.458804634', 'outward_z': '-0.888537173'}
PROFILE=['Maison des plantes près des tables de lecture', 'Maison des plantes près des tables de lecture', 'occupants partagent herbier et lettres', 'maison_des_plantes_près_des_tables_de_lecture', 'herbier', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:planter:bookrest']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
