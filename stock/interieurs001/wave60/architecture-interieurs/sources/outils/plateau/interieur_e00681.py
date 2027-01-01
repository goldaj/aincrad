"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00681'
SCENE='E00681'
ROW={'origin': 'E00681', 'entrance_id': '100681', 'model': 'Cite0', 'sx': '0.740555533', 'sy': '1.014109731', 'sz': '1.228448231', 'shell_width': '12.322844065', 'shell_depth': '12.579309887', 'ground_storey_height': '3.883026159', 'upper_storey_height': '3.153881263', 'storeys': '2', 'door_width': '1.673655504', 'door_height': '2.780688882', 'door_local_x': '0.000000000', 'threshold_x': '2586.014347839', 'threshold_z': '1442.120600586', 'outward_x': '-0.493790107', 'outward_z': '-0.869581123'}
PROFILE=['Salle des jeux à jetons de bois sculpté', 'Salle des jeux à jetons de bois sculpté', 'occupants partagent jetons et graphique', 'salle_des_jeux_à_jetons_de_bois_sculpté', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:gameboard:pigmenttray']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
