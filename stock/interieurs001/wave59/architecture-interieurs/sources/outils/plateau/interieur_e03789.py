"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03789'
SCENE='E03789'
ROW={'origin': 'E03789', 'entrance_id': '103789', 'model': 'Cite5', 'sx': '0.872777784', 'sy': '1.061382055', 'sz': '0.875862082', 'shell_width': '14.523022324', 'shell_depth': '8.968827716', 'ground_storey_height': '3.966384741', 'upper_storey_height': '3.300898192', 'storeys': '3', 'door_width': '1.972477792', 'door_height': '2.910309596', 'door_local_x': '0.000000000', 'threshold_x': '4302.263916779', 'threshold_z': '2113.528213806', 'outward_x': '-0.320282320', 'outward_z': '0.947322139'}
PROFILE=['Salle des dessins de carreaux de cuisine', 'Salle des dessins de carreaux de cuisine', 'occupants partagent graphique et formes', 'salle_des_dessins_de_carreaux_de_cuisine', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:slate:breadboard']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
