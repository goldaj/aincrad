"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00699'
SCENE='E00699'
ROW={'origin': 'E00699', 'entrance_id': '100699', 'model': 'Cite9', 'sx': '0.704444438', 'sy': '1.088522315', 'sz': '0.824999986', 'shell_width': '11.721955454', 'shell_depth': '8.447999856', 'ground_storey_height': '4.067807891', 'upper_storey_height': '3.385304400', 'storeys': '3', 'door_width': '1.592044431', 'door_height': '2.984728188', 'door_local_x': '0.000000000', 'threshold_x': '2086.649969139', 'threshold_z': '1457.225995483', 'outward_x': '0.061571156', 'outward_z': '0.998102697'}
PROFILE=['Salle des peignes de petit atelier', 'Salle des peignes de petit atelier', 'occupants partagent formes et souvenirs', 'salle_des_peignes_de_petit_atelier', 'formes', 'effets', 'souvenirs', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:comb:duster']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
