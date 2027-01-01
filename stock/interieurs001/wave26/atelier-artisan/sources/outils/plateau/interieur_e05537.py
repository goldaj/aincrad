"""E05537 — Maison-atelier de montage de petits anneaux de tirage de tiroirs ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E05537', 'entrance_id': '105537', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+09', 'plan_x': '-349.400000000', 'plan_z': '2618.810000000', 'game_x': '2484.600097656', 'game_y': '0.839999974', 'game_z': '2400.810058594', 'angle_rad': '-2.504023853', 'sx': '0.909999993', 'sy': '1.049426556', 'sz': '1.253448286', 'threshold_x': '2488.420165710', 'threshold_z': '2395.653181763', 'outward_x': '0.595243624', 'outward_z': '-0.803545287', 'shell_width': '15.142399885', 'shell_depth': '12.835310450', 'ground_storey_height': '4.018254282', 'upper_storey_height': '3.263716588', 'storeys': '2', 'door_width': '2.056599984', 'door_height': '2.877527616', 'door_local_x': '0.000000000', 'door_local_z': '6.417655225', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=41
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
