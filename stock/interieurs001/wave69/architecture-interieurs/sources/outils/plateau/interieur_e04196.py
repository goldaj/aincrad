"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04196'
SCENE='E04196'
ROW={'origin': 'E04196', 'entrance_id': '104196', 'model': 'Cite1', 'sx': '0.884999992', 'sy': '0.956811607', 'sz': '1.249137900', 'shell_width': '14.726399859', 'shell_depth': '12.791172094', 'ground_storey_height': '3.575604975', 'upper_storey_height': '2.975684097', 'storeys': '3', 'door_width': '2.000099981', 'door_height': '2.623577426', 'door_local_x': '0.000000000', 'threshold_x': '1161.768974152', 'threshold_z': '2177.862832031', 'outward_x': '0.390731147', 'outward_z': '-0.920504846'}
PROFILE=['Atelier des plans de passerelles pour jardins', 'Atelier des plans de passerelles pour jardins', 'occupants partagent carte et herbier', 'atelier_des_plans_de_passerelles_pour_jardins', 'carte', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:bridge:gardenlabel']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
