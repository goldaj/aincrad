"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02587'
SCENE='E02587'
ROW={'origin': 'E02587', 'entrance_id': '102587', 'model': 'Cite5', 'sx': '0.862777767', 'sy': '1.076518655', 'sz': '1.189655178', 'shell_width': '14.356622039', 'shell_depth': '12.182069019', 'ground_storey_height': '4.022950213', 'upper_storey_height': '3.347973017', 'storeys': '3', 'door_width': '1.949877753', 'door_height': '2.951814152', 'door_local_x': '0.000000000', 'threshold_x': '2792.259994507', 'threshold_z': '1858.660160217', 'outward_x': '-0.615661450', 'outward_z': '-0.788010773'}
PROFILE=['Atelier des mesures de consoles de salle de fête', 'Atelier des mesures de consoles de salle de fête', 'occupants partagent formes et lettres', 'atelier_des_mesures_de_consoles_de_salle_de_fête', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:measure:breadboard']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
