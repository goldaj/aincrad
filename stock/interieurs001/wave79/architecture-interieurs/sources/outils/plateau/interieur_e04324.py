"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04324'
SCENE='E04324'
ROW={'origin': 'E04324', 'entrance_id': '104324', 'model': 'Cite5', 'sx': '0.990555553', 'sy': '1.002614379', 'sz': '1.200862075', 'shell_width': '16.482844408', 'shell_depth': '12.296827652', 'ground_storey_height': '3.746769934', 'upper_storey_height': '3.118130718', 'storeys': '3', 'door_width': '2.238655551', 'door_height': '2.749168627', 'door_local_x': '0.000000000', 'threshold_x': '2680.711203613', 'threshold_z': '2200.575041504', 'outward_x': '-0.669908465', 'outward_z': '-0.742443701'}
PROFILE=['Salle de lecture des échantillons de pigments', 'Salle de lecture des échantillons de pigments', 'occupants partagent lettres et graphique', 'salle_de_lecture_des_échantillons_de_pigments', 'lettres', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:bookrest:pigmenttray']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
