"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03983'
SCENE='E03983'
ROW={'origin': 'E03983', 'entrance_id': '103983', 'model': 'Cite6', 'sx': '1.146666658', 'sy': '0.976264596', 'sz': '1.031896530', 'shell_width': '19.080533188', 'shell_depth': '10.566620466', 'ground_storey_height': '3.935322586', 'upper_storey_height': '3.036182894', 'storeys': '2', 'door_width': '2.591466647', 'door_height': '2.676917522', 'door_local_x': '0.000000000', 'threshold_x': '3840.183125000', 'threshold_z': '2141.844956360', 'outward_x': '0.284517351', 'outward_z': '-0.958670891'}
PROFILE=['Salle des réunions des lecteurs du soir', 'Salle des réunions des lecteurs du soir', 'occupants partagent volumes et lettres', 'réunions_des_lecteurs_du_soir', 'volumes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:bookrest:bell']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
