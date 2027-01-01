"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04623'
SCENE='E04623'
ROW={'origin': 'E04623', 'entrance_id': '104623', 'model': 'Cite9', 'sx': '0.746666680', 'sy': '1.102596521', 'sz': '1.028448253', 'shell_width': '12.424533549', 'shell_depth': '10.531310107', 'ground_storey_height': '4.120403200', 'upper_storey_height': '3.429075181', 'storeys': '3', 'door_width': '1.687466696', 'door_height': '3.023319662', 'door_local_x': '0.000000000', 'threshold_x': '4565.929850464', 'threshold_z': '2258.989868774', 'outward_x': '0.472858354', 'outward_z': '0.881138455'}
PROFILE=['Salle des poids des recettes', 'Salle des poids des recettes', 'occupants partagent tasses et formes', 'salle_des_poids_des_recettes', 'tasses', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:scale:breadboard']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
