"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02858'
SCENE='E02858'
ROW={'origin': 'E02858', 'entrance_id': '102858', 'model': 'Cite9', 'sx': '1.421666691', 'sy': '1.075002074', 'sz': '0.898275866', 'shell_width': '23.656533734', 'shell_depth': '9.198344864', 'ground_storey_height': '4.017282751', 'upper_storey_height': '3.343256451', 'storeys': '3', 'door_width': '3.212966721', 'door_height': '2.947655688', 'door_local_x': '0.000000000', 'threshold_x': '2760.966448975', 'threshold_z': '1909.223123169', 'outward_x': '-0.620463630', 'outward_z': '-0.784235222'}
PROFILE=['Salle des repas des céramistes de pigment', 'Salle des repas des céramistes de pigment', 'occupants partagent effets et formes', 'salle_des_repas_des_céramistes_de_pigment', 'effets', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:breadboard:pigmenttray']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
