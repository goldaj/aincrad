"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01603'
SCENE='E01603'
ROW={'origin': 'E01603', 'entrance_id': '101603', 'model': 'Cite8', 'sx': '0.794444446', 'sy': '1.071391582', 'sz': '1.162068978', 'shell_width': '13.219555588', 'shell_depth': '11.899586332', 'ground_storey_height': '4.102358369', 'upper_storey_height': '3.332027822', 'storeys': '2', 'door_width': '1.795444449', 'door_height': '2.937755719', 'door_local_x': '0.000000000', 'threshold_x': '2037.878626709', 'threshold_z': '1670.013140869', 'outward_x': '0.537593989', 'outward_z': '-0.843203833'}
PROFILE=['Salle des équipes de nettoyage des ateliers de peinture', 'Salle des équipes de nettoyage des ateliers de peinture', 'occupants partagent effets et graphique', 'salle_des_équipes_de_nettoyage_des_ateliers_de_peinture', 'effets', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:duster:pigmenttray']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
