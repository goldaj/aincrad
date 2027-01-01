"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01027'
SCENE='E01027'
ROW={'origin': 'E01027', 'entrance_id': '101027', 'model': 'Cite4', 'sx': '0.727777800', 'sy': '0.995627165', 'sz': '0.946551721', 'shell_width': '12.110222586', 'shell_depth': '9.692689618', 'ground_storey_height': '3.812256414', 'upper_storey_height': '3.096400483', 'storeys': '2', 'door_width': '1.644777827', 'door_height': '2.730009686', 'door_local_x': '0.000000000', 'threshold_x': '3914.628615417', 'threshold_z': '1544.029279480', 'outward_x': '-0.604877099', 'outward_z': '0.796318840'}
PROFILE=['Atelier des bandes de tissage de couvertures', 'Atelier des bandes de tissage de couvertures', 'occupants partagent formes et graphique', 'atelier_des_bandes_de_tissage_de_couvertures', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:weavepanel:measure']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
