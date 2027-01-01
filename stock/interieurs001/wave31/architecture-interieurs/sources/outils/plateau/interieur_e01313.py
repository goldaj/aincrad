"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01313'
SCENE='E01313'
ROW={'origin': 'E01313', 'entrance_id': '101313', 'model': 'Cite6', 'sx': '0.918888860', 'sy': '0.959411144', 'sz': '1.030172440', 'shell_width': '15.290310636', 'shell_depth': '10.548965788', 'ground_storey_height': '3.867386322', 'upper_storey_height': '2.983768659', 'storeys': '2', 'door_width': '2.076688824', 'door_height': '2.630705358', 'door_local_x': '0.000000000', 'threshold_x': '2397.428648987', 'threshold_z': '1605.852294922', 'outward_x': '-0.132948364', 'outward_z': '-0.991122965'}
PROFILE=['Salle des jeux aux petits pions', 'Salle des jeux aux petits pions', 'occupants partagent jetons et formes', 'salle_des_jeux_aux_petits_pions', 'jetons', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:gameboard:beadtray']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
