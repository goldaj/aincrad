"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01982'
SCENE='E01982'
ROW={'origin': 'E01982', 'entrance_id': '101982', 'model': 'Cite1', 'sx': '1.314999970', 'sy': '1.068515539', 'sz': '1.098275890', 'shell_width': '21.881599507', 'shell_depth': '11.246345114', 'ground_storey_height': '3.993042570', 'upper_storey_height': '3.323083327', 'storeys': '3', 'door_width': '2.971899933', 'door_height': '2.929869608', 'door_local_x': '0.000000000', 'threshold_x': '2346.171867390', 'threshold_z': '1746.280700684', 'outward_x': '-0.036992539', 'outward_z': '-0.999315542'}
PROFILE=['Salle des outils de jardin et lettres de commande', 'Salle des outils de jardin et lettres de commande', 'occupants partagent herbier et lettres', 'salle_des_outils_de_jardin_et_lettres_de_commande', 'herbier', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:rake:writingcase']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
