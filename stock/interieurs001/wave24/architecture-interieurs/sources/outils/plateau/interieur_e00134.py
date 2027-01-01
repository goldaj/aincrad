"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00134'
SCENE='E00134'
ROW={'origin': 'E00134', 'entrance_id': '100134', 'model': 'Cite7', 'sx': '0.864999983', 'sy': '1.088096023', 'sz': '1.000862051', 'shell_width': '14.393599719', 'shell_depth': '10.248827398', 'ground_storey_height': '3.907352817', 'upper_storey_height': '3.383978630', 'storeys': '3', 'door_width': '1.954899962', 'door_height': '2.983559294', 'door_local_x': '0.000000000', 'threshold_x': '3128.498288574', 'threshold_z': '1260.643754272', 'outward_x': '-0.611112653', 'outward_z': '-0.791543634'}
PROFILE=['Atelier des modèles de charpentes civiles', 'Atelier des modèles de charpentes civiles', 'apprentis bâtisseurs assemblent petits modèles', 'charpentes_civiles', 'maquette', 'effets', 'plans', '63503c', 'a48764', '6c8390', 'e8e0d2', '504033', 'framed:modelarch:measure']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
