"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01765'
SCENE='E01765'
ROW={'origin': 'E01765', 'entrance_id': '101765', 'model': 'Cite7', 'sx': '0.921111130', 'sy': '1.109577417', 'sz': '0.943965542', 'shell_width': '15.327289202', 'shell_depth': '9.666207154', 'ground_storey_height': '3.984492506', 'upper_storey_height': '3.450785768', 'storeys': '3', 'door_width': '2.081711154', 'door_height': '3.042461278', 'door_local_x': '0.000000000', 'threshold_x': '2309.355246925', 'threshold_z': '1698.768775940', 'outward_x': '-0.114763770', 'outward_z': '-0.993392811'}
PROFILE=["Bureau des étalons de pesée pour outils d'entretien", "Bureau des étalons de pesée pour outils d'entretien", 'occupants partagent formes et effets', "bureau_des_étalons_de_pesée_pour_outils_d'entretien", 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:scale:duster']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
