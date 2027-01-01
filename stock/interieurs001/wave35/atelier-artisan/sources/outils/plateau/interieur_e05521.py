"""E05521 — Maison-atelier de montage de petites boîtes à ouverture frontale ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E05521', 'entrance_id': '105521', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1697.090000000', 'plan_z': '2616.630000000', 'game_x': '1136.910034180', 'game_y': '0.845479965', 'game_z': '2398.629882812', 'angle_rad': '-2.561445212', 'sx': '1.230000050', 'sy': '1.016744494', 'sz': '1.157758631', 'threshold_x': '1140.159299927', 'threshold_z': '2393.672041931', 'outward_x': '0.548147260', 'outward_z': '-0.836381839', 'shell_width': '20.467200840', 'shell_depth': '11.855448385', 'ground_storey_height': '3.799574176', 'upper_storey_height': '3.162075378', 'storeys': '3', 'door_width': '2.779800114', 'door_height': '2.787913404', 'door_local_x': '0.000000000', 'door_local_z': '5.927724192', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=111
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
