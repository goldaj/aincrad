"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02974'
SCENE='E02974'
ROW={'origin': 'E02974', 'entrance_id': '102974', 'model': 'Cite9', 'sx': '1.303333303', 'sy': '1.113099575', 'sz': '1.205172408', 'shell_width': '21.687466163', 'shell_depth': '12.340965455', 'ground_storey_height': '4.159653112', 'upper_storey_height': '3.461739678', 'storeys': '3', 'door_width': '2.945533265', 'door_height': '3.052119035', 'door_local_x': '0.000000000', 'threshold_x': '3431.633712463', 'threshold_z': '1942.046990967', 'outward_x': '0.242091252', 'outward_z': '0.970253485'}
PROFILE=['Salle des outils de jardin et éclairage de travail', 'Salle des outils de jardin et éclairage de travail', 'occupants partagent herbier et effets', 'salle_des_outils_de_jardin_et_éclairage_de_travail', 'herbier', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:rake:candlestand']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
