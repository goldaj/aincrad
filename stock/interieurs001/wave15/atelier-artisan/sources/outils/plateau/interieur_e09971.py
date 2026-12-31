"""E09971 — Atelier des paniers à poignées cousues ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E09971', 'entrance_id': '109971', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+12', 'plan_x': '-442.740000000', 'plan_z': '3350.430000000', 'game_x': '2391.260009766', 'game_y': '-0.059999999', 'game_z': '3132.429931641', 'angle_rad': '0.415213796', 'sx': '1.249444488', 'sy': '1.085501552', 'sz': '0.945689680', 'threshold_x': '2389.306844482', 'threshold_z': '3136.860444336', 'outward_x': '-0.403385569', 'outward_z': '0.915030099', 'shell_width': '20.790756282', 'shell_depth': '9.683862322', 'ground_storey_height': '4.156385441', 'upper_storey_height': '3.375909826', 'storeys': '2', 'door_width': '2.823744543', 'door_height': '2.976445255', 'door_local_x': '0.000000000', 'door_local_z': '4.841931161', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=396
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
