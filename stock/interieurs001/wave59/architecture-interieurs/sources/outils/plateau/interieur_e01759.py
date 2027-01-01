"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01759'
SCENE='E01759'
ROW={'origin': 'E01759', 'entrance_id': '101759', 'model': 'Cite8', 'sx': '1.369444457', 'sy': '1.060981989', 'sz': '0.949137940', 'shell_width': '22.787555759', 'shell_depth': '9.719172508', 'ground_storey_height': '4.062500036', 'upper_storey_height': '3.299653986', 'storeys': '2', 'door_width': '3.094944472', 'door_height': '2.909212614', 'door_local_x': '0.000000000', 'threshold_x': '1330.496851501', 'threshold_z': '1698.960321350', 'outward_x': '0.631082057', 'outward_z': '-0.775716080'}
PROFILE=['Atelier des bandes de tissage de tentures de couloir', 'Atelier des bandes de tissage de tentures de couloir', 'occupants partagent formes et graphique', 'atelier_des_bandes_de_tissage_de_tentures_de_couloir', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:weavepanel:measure']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
