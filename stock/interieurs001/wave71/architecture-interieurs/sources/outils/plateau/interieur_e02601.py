"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02601'
SCENE='E02601'
ROW={'origin': 'E02601', 'entrance_id': '102601', 'model': 'Cite7', 'sx': '1.185555576', 'sy': '1.056776643', 'sz': '1.033620740', 'shell_width': '19.727644782', 'shell_depth': '10.584276375', 'ground_storey_height': '3.794884924', 'upper_storey_height': '3.286575359', 'storeys': '3', 'door_width': '2.679355601', 'door_height': '2.897681555', 'door_local_x': '0.000000000', 'threshold_x': '3329.449329300', 'threshold_z': '1860.273355713', 'outward_x': '-0.168317336', 'outward_z': '-0.985732862'}
PROFILE=['Salle des repas des tisserands du quartier', 'Salle des repas des tisserands du quartier', 'occupants partagent effets et formes', 'salle_des_repas_des_tisserands_du_quartier', 'effets', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:breadboard:shuttle']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
