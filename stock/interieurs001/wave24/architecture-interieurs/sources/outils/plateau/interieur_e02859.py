"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02859'
SCENE='E02859'
ROW={'origin': 'E02859', 'entrance_id': '102859', 'model': 'Cite9', 'sx': '0.746111116', 'sy': '0.987348676', 'sz': '1.097413787', 'shell_width': '12.415288966', 'shell_depth': '11.237517183', 'ground_storey_height': '3.689722001', 'upper_storey_height': '3.070654382', 'storeys': '3', 'door_width': '1.686211122', 'door_height': '2.707310069', 'door_local_x': '0.000000000', 'threshold_x': '2459.852757874', 'threshold_z': '1917.389684448', 'outward_x': '0.664317661', 'outward_z': '0.747450363'}
PROFILE=['Cercle des modèles de poutres et cadres', 'Cercle des modèles de poutres et cadres', 'apprentis bâtisseurs préparent formes décoratives', 'modeles_poutres', 'maquette', 'effets', 'plans', '6a5546', 'ac9674', '6d795e', 'ded9ca', '554437', 'lowcase:modelarch:measure']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
