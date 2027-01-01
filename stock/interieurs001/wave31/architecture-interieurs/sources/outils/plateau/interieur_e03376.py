"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03376'
SCENE='E03376'
ROW={'origin': 'E03376', 'entrance_id': '103376', 'model': 'Cite4', 'sx': '1.166111129', 'sy': '0.961829007', 'sz': '1.134482767', 'shell_width': '19.404089185', 'shell_depth': '11.617103533', 'ground_storey_height': '3.682843267', 'upper_storey_height': '2.991288211', 'storeys': '2', 'door_width': '2.635411151', 'door_height': '2.637335136', 'door_local_x': '0.000000000', 'threshold_x': '1067.513973579', 'threshold_z': '2020.714187012', 'outward_x': '-0.038911016', 'outward_z': '0.999242680'}
PROFILE=['Salle des dessins de couleur', 'Salle des dessins de couleur', 'occupants partagent graphique et formes', 'salle_des_dessins_de_couleur', 'graphique', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:tilemodel:pigmenttray']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
