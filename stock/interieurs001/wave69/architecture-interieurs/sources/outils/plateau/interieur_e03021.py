"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03021'
SCENE='E03021'
ROW={'origin': 'E03021', 'entrance_id': '103021', 'model': 'Cite0', 'sx': '0.916666665', 'sy': '1.029086828', 'sz': '1.055172412', 'shell_width': '15.253333310', 'shell_depth': '10.804965498', 'ground_storey_height': '3.940373465', 'upper_storey_height': '3.200460036', 'storeys': '2', 'door_width': '2.071666664', 'door_height': '2.821756083', 'door_local_x': '0.000000000', 'threshold_x': '4078.790197906', 'threshold_z': '1938.435785522', 'outward_x': '0.268415468', 'outward_z': '-0.963303242'}
PROFILE=['Atelier des navettes de bandes décoratives', 'Atelier des navettes de bandes décoratives', 'occupants partagent formes et effets', 'atelier_des_navettes_de_bandes_décoratives', 'formes', 'effets', 'effets', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:shuttle:moulding']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
