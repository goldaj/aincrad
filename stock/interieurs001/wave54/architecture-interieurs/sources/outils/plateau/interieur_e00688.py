"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00688'
SCENE='E00688'
ROW={'origin': 'E00688', 'entrance_id': '100688', 'model': 'Cite0', 'sx': '1.004444449', 'sy': '1.040091038', 'sz': '0.878448307', 'shell_width': '16.713955638', 'shell_depth': '8.995310666', 'ground_storey_height': '3.982508584', 'upper_storey_height': '3.234683127', 'storeys': '2', 'door_width': '2.270044456', 'door_height': '2.851929626', 'door_local_x': '0.000000000', 'threshold_x': '3949.680370026', 'threshold_z': '1455.081895142', 'outward_x': '-0.493486520', 'outward_z': '0.869753445'}
PROFILE=['Maison des sonneurs des repas collectifs', 'Maison des sonneurs des repas collectifs', 'occupants partagent formes et lettres', 'maison_des_sonneurs_des_repas_collectifs', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:bell:breadboard']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
