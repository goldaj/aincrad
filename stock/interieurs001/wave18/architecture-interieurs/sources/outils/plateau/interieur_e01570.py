"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e01570'
SCENE='E01570'
ROW={'origin': 'E01570', 'entrance_id': '101570', 'model': 'Cite8', 'sx': '1.358333296', 'sy': '1.060389280', 'sz': '1.196551732', 'shell_width': '22.602666048', 'shell_depth': '12.252689737', 'ground_storey_height': '4.060230554', 'upper_storey_height': '3.297810662', 'storeys': '2', 'door_width': '3.069833249', 'door_height': '2.907587407', 'door_local_x': '0.000000000', 'threshold_x': '2548.278893585', 'threshold_z': '1661.716009521', 'outward_x': '-0.027921640', 'outward_z': '-0.999610115'}
PROFILE=['Salle des repas de retour', 'Salle des repas de retour', 'aventuriers de quartier se retrouvent pour repas', 'repas_retour', 'pain', 'effets', 'tasses', '574b41', '988776', '9a7567', 'e9dfcf', '463b33', 'chestdesk:breadboard:bottle']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
