"""E08287 — Maison-atelier de présentation des petits plats à fruit et fromage en deux tranches ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E08287', 'entrance_id': '108287', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-2008.130000000', 'plan_z': '3095.400000000', 'game_x': '825.869995117', 'game_y': '0.250400007', 'game_z': '2877.399902344', 'angle_rad': '-0.560948796', 'sx': '1.084444443', 'sy': '1.027191758', 'sz': '1.230172390', 'threshold_x': '829.220724182', 'threshold_z': '2882.733146973', 'outward_x': '0.531989831', 'outward_z': '0.846750742', 'shell_width': '18.045155533', 'shell_depth': '12.596965276', 'ground_storey_height': '3.838615600', 'upper_storey_height': '3.194566368', 'storeys': '3', 'door_width': '2.450844441', 'door_height': '2.816559801', 'door_local_x': '0.000000000', 'door_local_z': '6.298482638', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=262
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
