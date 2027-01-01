"""E05115 — Maison-atelier de fabrication des petites boîtes à graines à deux tiroirs ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E05115', 'entrance_id': '105115', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+09', 'plan_x': '-1138.930000000', 'plan_z': '2552.660000000', 'game_x': '1695.069946289', 'game_y': '0.930000007', 'game_z': '2334.659912109', 'angle_rad': '2.415012116', 'sx': '0.893333343', 'sy': '0.998752117', 'sz': '1.048275869', 'threshold_x': '1691.504438782', 'threshold_z': '2330.648217163', 'outward_x': '-0.664317645', 'outward_z': '-0.747450377', 'shell_width': '14.865066831', 'shell_depth': '10.734344904', 'ground_storey_height': '3.824221857', 'upper_storey_height': '3.106119084', 'storeys': '2', 'door_width': '2.018933356', 'door_height': '2.738578305', 'door_local_x': '0.000000000', 'door_local_z': '5.367172452', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=82
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
