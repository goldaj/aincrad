"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00773'
SCENE='E00773'
ROW={'origin': 'E00773', 'entrance_id': '100773', 'model': 'Cite3', 'sx': '1.118333313', 'sy': '1.047697783', 'sz': '0.878448299', 'shell_width': '18.609066331', 'shell_depth': '8.995310582', 'ground_storey_height': '3.762282737', 'upper_storey_height': '3.258340104', 'storeys': '3', 'door_width': '2.527433288', 'door_height': '2.872787320', 'door_local_x': '0.000000000', 'threshold_x': '3798.423563690', 'threshold_z': '1477.487919617', 'outward_x': '-0.552809924', 'outward_z': '0.833307379'}
PROFILE=['Maison des guides des voies', 'Maison des guides des voies', 'occupants partagent carte et lettres', 'maison_des_guides_des_voies', 'carte', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:routeboard:bridge']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
