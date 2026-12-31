"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0317'
SCENE='L0317'
ROW={'origin': 'L0317', 'entrance_id': '300317', 'model': 'Logette2', 'sx': '1.272061852', 'sy': '1.065400004', 'sz': '1.265880314', 'shell_width': '11.865792958', 'shell_depth': '7.980109498', 'ground_storey_height': '4.313804618', 'upper_storey_height': '3.527539415', 'storeys': '3', 'door_width': '2.348226179', 'door_height': '3.065155813', 'door_local_x': '3.825089990', 'threshold_x': '2413.741797727', 'threshold_z': '3057.821585521', 'outward_x': '-0.364552045', 'outward_z': '0.931183015'}
PROFILE=['Foyer de l’apprentie menuisière', 'Apprentie menuisière', 'résidence d’une apprentie fabriquant des modèles inertes', 'woodstudy', 'maquette', 'gabarits', 'formes', '69495f', '9e6282', '547a5d', 'e3b6cb', '546975', 'vie']
INDEX=20
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
