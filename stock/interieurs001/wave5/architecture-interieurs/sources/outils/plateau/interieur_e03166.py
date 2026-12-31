"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e03166'
SCENE='E03166'
ROW={'origin': 'E03166', 'entrance_id': '103166', 'model': 'Cite8', 'sx': '1.116111096', 'sy': '1.086123466', 'sz': '1.134482803', 'shell_width': '18.572088644', 'shell_depth': '11.617103908', 'ground_storey_height': '4.158766753', 'upper_storey_height': '3.377843981', 'storeys': '2', 'door_width': '2.522411078', 'door_height': '2.978150545', 'door_local_x': '0.000000000', 'threshold_x': '4769.392857513', 'threshold_z': '1981.091282959', 'outward_x': '0.096888080', 'outward_z': '0.995295283'}
PROFILE=['Maison de lecture des panneaux de forme', 'Lecture de formes', 'apprentis des formes et symboles neutres', 'formes_reperes', 'graphique', 'pupitres', 'formes', '695042', 'bb9c78', '866584', 'e5d7c4', '658175', 'atelier']
INDEX=18
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
