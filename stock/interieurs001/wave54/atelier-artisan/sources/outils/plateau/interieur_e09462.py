"""E09462 — Maison-atelier de coffrets à deux compartiments à boutons ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E09462', 'entrance_id': '109462', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+11', 'plan_x': '2330.540000000', 'plan_z': '3273.260000000', 'game_x': '5164.540039062', 'game_y': '0.029999999', 'game_z': '3055.260009766', 'angle_rad': '2.717826720', 'sx': '1.232222224', 'sy': '1.113938093', 'sz': '0.838793086', 'threshold_x': '5162.774107361', 'threshold_z': '3051.345261841', 'outward_x': '-0.411196186', 'outward_z': '-0.911546870', 'shell_width': '20.504177800', 'shell_depth': '8.589241198', 'ground_storey_height': '4.162786654', 'upper_storey_height': '3.464347470', 'storeys': '3', 'door_width': '2.784822225', 'door_height': '3.054418252', 'door_local_x': '0.000000000', 'door_local_z': '4.294620599', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=339
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
