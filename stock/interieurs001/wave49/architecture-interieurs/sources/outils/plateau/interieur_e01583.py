"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01583'
SCENE='E01583'
ROW={'origin': 'E01583', 'entrance_id': '101583', 'model': 'Cite6', 'sx': '0.814444454', 'sy': '1.027149439', 'sz': '1.096551766', 'shell_width': '13.552355710', 'shell_depth': '11.228690080', 'ground_storey_height': '4.140439388', 'upper_storey_height': '3.194434755', 'storeys': '2', 'door_width': '1.840644465', 'door_height': '2.816443761', 'door_local_x': '0.000000000', 'threshold_x': '2517.352587643', 'threshold_z': '1665.629859009', 'outward_x': '-0.038736614', 'outward_z': '-0.999249456'}
PROFILE=['Maison des lecteurs de courriers', 'Maison des lecteurs de courriers', 'occupants partagent lettres et formes', 'maison_des_lecteurs_de_courriers', 'lettres', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:bookrest:memorybox']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
