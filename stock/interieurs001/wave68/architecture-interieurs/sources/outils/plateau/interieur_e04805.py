"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04805'
SCENE='E04805'
ROW={'origin': 'E04805', 'entrance_id': '104805', 'model': 'Cite8', 'sx': '1.110555546', 'sy': '1.085109353', 'sz': '0.822413778', 'shell_width': '18.479644287', 'shell_depth': '8.421517088', 'ground_storey_height': '4.154883713', 'upper_storey_height': '3.374690088', 'storeys': '2', 'door_width': '2.509855534', 'door_height': '2.975369846', 'door_local_x': '0.000000000', 'threshold_x': '1481.362633514', 'threshold_z': '2286.998302307', 'outward_x': '-0.431613484', 'outward_z': '0.902058646'}
PROFILE=['Maison des plantes pour repas communautaires', 'Maison des plantes pour repas communautaires', 'occupants partagent herbier et effets', 'maison_des_plantes_pour_repas_communautaires', 'herbier', 'effets', 'effets', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:planter:breadboard']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
