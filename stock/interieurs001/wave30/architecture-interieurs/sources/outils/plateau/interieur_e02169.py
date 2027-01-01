"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02169'
SCENE='E02169'
ROW={'origin': 'E02169', 'entrance_id': '102169', 'model': 'Cite3', 'sx': '1.101666685', 'sy': '1.036416650', 'sz': '1.099999962', 'shell_width': '18.331733638', 'shell_depth': '11.263999611', 'ground_storey_height': '3.721772189', 'upper_storey_height': '3.223255781', 'storeys': '3', 'door_width': '2.489766708', 'door_height': '2.841854454', 'door_local_x': '0.000000000', 'threshold_x': '4320.905630646', 'threshold_z': '1780.552167358', 'outward_x': '0.308186920', 'outward_z': '-0.951325823'}
PROFILE=['Cercle des maquettes de passerelles', 'Cercle des maquettes de passerelles', 'occupants partagent maquette et plans', 'cercle_des_maquettes_de_passerelles', 'maquette', 'effets', 'plans', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:bridge:modelarch']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
