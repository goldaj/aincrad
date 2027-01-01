"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04093'
SCENE='E04093'
ROW={'origin': 'E04093', 'entrance_id': '104093', 'model': 'Cite7', 'sx': '0.782222243', 'sy': '1.144980192', 'sz': '1.141379282', 'shell_width': '13.016178130', 'shell_depth': '11.687723851', 'ground_storey_height': '4.111623870', 'upper_storey_height': '3.560888398', 'storeys': '3', 'door_width': '1.767822270', 'door_height': '3.139535687', 'door_local_x': '0.000000000', 'threshold_x': '1261.728583679', 'threshold_z': '2171.839001465', 'outward_x': '-0.361299107', 'outward_z': '0.932449975'}
PROFILE=['Salle des petits jeux de parcours', 'Salle des petits jeux de parcours', 'occupants partagent jetons et carte', 'salle_des_petits_jeux_de_parcours', 'jetons', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:gameboard:routeboard']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
