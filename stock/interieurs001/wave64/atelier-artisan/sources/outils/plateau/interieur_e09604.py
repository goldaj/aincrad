"""E09604 — Maison-atelier de maquettes de pontons à deux rambardes croisées ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E09604', 'entrance_id': '109604', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+12', 'plan_x': '2035.270000000', 'plan_z': '3293.910000000', 'game_x': '4869.270019531', 'game_y': '0.006360000', 'game_z': '3075.909912109', 'angle_rad': '2.732836555', 'sx': '1.206111119', 'sy': '1.058619857', 'sz': '1.191379359', 'threshold_x': '4866.845518188', 'threshold_z': '3070.312581177', 'outward_x': '-0.397468212', 'outward_z': '-0.917615944', 'shell_width': '20.069689018', 'shell_depth': '12.199724641', 'ground_storey_height': '3.801503906', 'upper_storey_height': '3.292307755', 'storeys': '3', 'door_width': '2.725811129', 'door_height': '2.902735647', 'door_local_x': '0.000000000', 'door_local_z': '6.099862321', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=320
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
