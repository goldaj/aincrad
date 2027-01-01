"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04981'
SCENE='E04981'
ROW={'origin': 'E04981', 'entrance_id': '104981', 'model': 'Cite1', 'sx': '1.072222201', 'sy': '1.108925104', 'sz': '0.895689642', 'shell_width': '17.841777427', 'shell_depth': '9.171861929', 'ground_storey_height': '4.144053114', 'upper_storey_height': '3.448757074', 'storeys': '3', 'door_width': '2.423222175', 'door_height': '3.040672636', 'door_local_x': '0.000000000', 'threshold_x': '4465.427721405', 'threshold_z': '2317.028021240', 'outward_x': '0.457408369', 'outward_z': '0.889256759'}
PROFILE=['Maison des petits dessins de jardin', 'Maison des petits dessins de jardin', 'occupants partagent graphique et herbier', 'maison_des_petits_dessins_de_jardin', 'graphique', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:slate:planter']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
