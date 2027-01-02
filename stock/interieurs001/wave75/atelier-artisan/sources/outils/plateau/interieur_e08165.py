"""E08165 — Maison-atelier de petits gâteaux à trois noix de tailles différentes ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E08165', 'entrance_id': '108165', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+11', 'plan_x': '-1623.030000000', 'plan_z': '3072.480000000', 'game_x': '1210.969970703', 'game_y': '0.282079995', 'game_z': '2854.479980469', 'angle_rad': '0.603883923', 'sx': '0.973888900', 'sy': '1.033536077', 'sz': '0.851724113', 'threshold_x': '1208.493702087', 'threshold_z': '2858.069536133', 'outward_x': '-0.567843747', 'outward_z': '0.823136367', 'shell_width': '16.205511302', 'shell_depth': '8.721654917', 'ground_storey_height': '3.711428051', 'upper_storey_height': '3.214297198', 'storeys': '3', 'door_width': '2.200988915', 'door_height': '2.833955922', 'door_local_x': '0.000000000', 'door_local_z': '4.360827458', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=226
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
