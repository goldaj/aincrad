"""E08329 — Atelier des petites coupes de desserts aux noix ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E08329', 'entrance_id': '108329', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1668.960000000', 'plan_z': '3102.940000000', 'game_x': '1165.040039062', 'game_y': '0.250000000', 'game_z': '2884.939941406', 'angle_rad': '-2.471909830', 'sx': '0.721666653', 'sy': '1.042780280', 'sz': '1.187931019', 'threshold_x': '1168.815491943', 'threshold_z': '2880.171378174', 'outward_x': '0.620737346', 'outward_z': '-0.784018588', 'shell_width': '12.008533109', 'shell_depth': '12.164413633', 'ground_storey_height': '3.992805693', 'upper_storey_height': '3.243046671', 'storeys': '2', 'door_width': '1.630966636', 'door_height': '2.859303528', 'door_local_x': '0.000000000', 'door_local_z': '6.082206816', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=304
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
