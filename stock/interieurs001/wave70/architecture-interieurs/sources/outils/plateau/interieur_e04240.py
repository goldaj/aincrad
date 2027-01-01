"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04240'
SCENE='E04240'
ROW={'origin': 'E04240', 'entrance_id': '104240', 'model': 'Cite0', 'sx': '1.063333358', 'sy': '1.033523917', 'sz': '1.002586231', 'shell_width': '17.693867082', 'shell_depth': '10.266483002', 'ground_storey_height': '3.957363079', 'upper_storey_height': '3.214259382', 'storeys': '2', 'door_width': '2.403133390', 'door_height': '2.833922581', 'door_local_x': '0.000000000', 'threshold_x': '2646.357793274', 'threshold_z': '2195.135727539', 'outward_x': '0.597625135', 'outward_z': '0.801775653'}
PROFILE=["Salle des tournois de toupies en salle d'études", "Salle des tournois de toupies en salle d'études", 'occupants partagent jetons et lettres', "salle_des_tournois_de_toupies_en_salle_d'études", 'jetons', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:top:bookrest']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
