"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01478'
SCENE='E01478'
ROW={'origin': 'E01478', 'entrance_id': '101478', 'model': 'Cite1', 'sx': '0.869444427', 'sy': '1.108880520', 'sz': '1.155172403', 'shell_width': '14.467555271', 'shell_depth': '11.828965403', 'ground_storey_height': '4.143886503', 'upper_storey_height': '3.448618417', 'storeys': '3', 'door_width': '1.964944406', 'door_height': '3.040550385', 'door_local_x': '0.000000000', 'threshold_x': '4038.070281067', 'threshold_z': '1643.850807800', 'outward_x': '0.512342688', 'outward_z': '-0.858781096'}
PROFILE=["Salle des échantillons de moulures d'armoires", "Salle des échantillons de moulures d'armoires", 'occupants partagent formes et graphique', "salle_des_échantillons_de_moulures_d'armoires", 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:moulding:top']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
