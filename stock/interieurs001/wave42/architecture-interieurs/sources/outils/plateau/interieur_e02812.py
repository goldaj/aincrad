"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02812'
SCENE='E02812'
ROW={'origin': 'E02812', 'entrance_id': '102812', 'model': 'Cite5', 'sx': '1.120000017', 'sy': '0.978331923', 'sz': '1.112069019', 'shell_width': '18.636800278', 'shell_depth': '11.387586757', 'ground_storey_height': '3.656026398', 'upper_storey_height': '3.042612282', 'storeys': '3', 'door_width': '2.531200038', 'door_height': '2.682586134', 'door_local_x': '0.000000000', 'threshold_x': '4187.140480804', 'threshold_z': '1909.445247192', 'outward_x': '-0.314323839', 'outward_z': '0.949315819'}
PROFILE=['Bureau des esquisses de ponts', 'Bureau des esquisses de ponts', 'occupants partagent carte et graphique', 'bureau_des_esquisses_de_ponts', 'carte', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:bridge:modelarch']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
