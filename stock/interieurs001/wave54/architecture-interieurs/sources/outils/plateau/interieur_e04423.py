"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04423'
SCENE='E04423'
ROW={'origin': 'E04423', 'entrance_id': '104423', 'model': 'Cite5', 'sx': '1.165555576', 'sy': '1.011511445', 'sz': '0.896551718', 'shell_width': '19.394844792', 'shell_depth': '9.180689589', 'ground_storey_height': '3.780018270', 'upper_storey_height': '3.145800594', 'storeys': '3', 'door_width': '2.634155603', 'door_height': '2.773564382', 'door_local_x': '0.000000000', 'threshold_x': '2061.013869476', 'threshold_z': '2226.200287781', 'outward_x': '0.445260394', 'outward_z': '0.895401129'}
PROFILE=['Salle des moulures de fenêtres hautes', 'Salle des moulures de fenêtres hautes', 'occupants partagent formes et graphique', 'salle_des_moulures_de_fenêtres_hautes', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:moulding:measure']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
