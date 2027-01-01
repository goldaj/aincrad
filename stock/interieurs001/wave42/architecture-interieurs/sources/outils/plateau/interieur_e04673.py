"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04673'
SCENE='E04673'
ROW={'origin': 'E04673', 'entrance_id': '104673', 'model': 'Cite5', 'sx': '1.028888899', 'sy': '1.004375577', 'sz': '1.043965516', 'shell_width': '17.120711280', 'shell_depth': '10.690206885', 'ground_storey_height': '3.753351531', 'upper_storey_height': '3.123608044', 'storeys': '3', 'door_width': '2.325288912', 'door_height': '2.753997832', 'door_local_x': '0.000000000', 'threshold_x': '4182.991833801', 'threshold_z': '2267.351478577', 'outward_x': '-0.321439459', 'outward_z': '0.946930132'}
PROFILE=['Maison des soigneurs de salle', 'Maison des soigneurs de salle', 'occupants partagent formes et lettres', 'maison_des_soigneurs_de_salle', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:duster:candlestand']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
