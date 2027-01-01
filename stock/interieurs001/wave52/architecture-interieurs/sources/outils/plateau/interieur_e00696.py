"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00696'
SCENE='E00696'
ROW={'origin': 'E00696', 'entrance_id': '100696', 'model': 'Cite5', 'sx': '1.397777823', 'sy': '1.022265077', 'sz': '0.884482755', 'shell_width': '23.259022967', 'shell_depth': '9.057103415', 'ground_storey_height': '3.820204591', 'upper_storey_height': '3.179244388', 'storeys': '3', 'door_width': '3.158977879', 'door_height': '2.803050840', 'door_local_x': '0.000000000', 'threshold_x': '3431.698593597', 'threshold_z': '1448.286774902', 'outward_x': '0.562804915', 'outward_z': '-0.826589758'}
PROFILE=['Cercle des lecteurs de botanique', 'Cercle des lecteurs de botanique', 'occupants partagent lettres et herbier', 'cercle_des_lecteurs_de_botanique', 'lettres', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:bookrest:rake']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
