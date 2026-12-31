"""E09916 — Sellerie des longs chemins ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E09916', 'entrance_id': '109916', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+12', 'plan_x': '-1530.920000000', 'plan_z': '3341.850000000', 'game_x': '1303.079956055', 'game_y': '-0.049999997', 'game_z': '3123.850097656', 'angle_rad': '-0.262672037', 'sx': '1.316666716', 'sy': '1.188635588', 'sz': '1.031896567', 'threshold_x': '1304.451830292', 'threshold_z': '3128.952188416', 'outward_x': '0.259661861', 'outward_z': '0.965699600', 'shell_width': '21.909334155', 'shell_depth': '10.566620848', 'ground_storey_height': '4.268390395', 'upper_storey_height': '3.696656678', 'storeys': '3', 'door_width': '2.975666778', 'door_height': '3.259238781', 'door_local_x': '0.000000000', 'door_local_z': '5.283310424', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=341
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
