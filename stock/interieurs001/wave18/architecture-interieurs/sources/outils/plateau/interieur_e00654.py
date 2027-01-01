"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e00654'
SCENE='E00654'
ROW={'origin': 'E00654', 'entrance_id': '100654', 'model': 'Cite1', 'sx': '1.143888912', 'sy': '0.927392483', 'sz': '1.124137927', 'shell_width': '19.034311497', 'shell_depth': '11.511172370', 'ground_storey_height': '3.465665708', 'upper_storey_height': '2.884190621', 'storeys': '3', 'door_width': '2.585188941', 'door_height': '2.542910188', 'door_local_x': '0.000000000', 'threshold_x': '3531.936416016', 'threshold_z': '1445.841743469', 'outward_x': '-0.556585637', 'outward_z': '0.830790243'}
PROFILE=['Atelier des modèles de places', 'Atelier des modèles de places', 'bâtisseurs préparent petits modèles de placette', 'places_modeles', 'maquette', 'effets', 'plans', '574b41', '988776', '9a7567', 'e9dfcf', '463b33', 'pairedplinth:bridge:moulding']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
