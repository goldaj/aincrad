"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01410'
SCENE='E01410'
ROW={'origin': 'E01410', 'entrance_id': '101410', 'model': 'Cite4', 'sx': '0.981111132', 'sy': '1.074293256', 'sz': '1.175862059', 'shell_width': '16.325689244', 'shell_depth': '12.040827487', 'ground_storey_height': '4.113468876', 'upper_storey_height': '3.341052026', 'storeys': '2', 'door_width': '2.217311159', 'door_height': '2.945712107', 'door_local_x': '0.000000000', 'threshold_x': '1829.795989990', 'threshold_z': '1640.337588501', 'outward_x': '0.436173652', 'outward_z': '0.899862515'}
PROFILE=['Cercle des mesures de teinte', 'Cercle des mesures de teinte', 'occupants partagent graphique et plans', 'cercle_des_mesures_de_teinte', 'graphique', 'effets', 'plans', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:measure:scale']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
