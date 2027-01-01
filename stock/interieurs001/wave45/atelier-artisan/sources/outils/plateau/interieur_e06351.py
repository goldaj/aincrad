"""E06351 — Maison-atelier de couture des pochettes à double couture apparente ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E06351', 'entrance_id': '106351', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+09', 'plan_x': '1854.120000000', 'plan_z': '2752.140000000', 'game_x': '4688.120117188', 'game_y': '0.680000007', 'game_z': '2534.139892578', 'angle_rad': '0.201585527', 'sx': '0.703333340', 'sy': '1.009906173', 'sz': '0.854310347', 'threshold_x': '4687.244327927', 'threshold_z': '2538.425388184', 'outward_x': '-0.200223003', 'outward_z': '0.979750350', 'shell_width': '11.703466778', 'shell_depth': '8.748137954', 'ground_storey_height': '3.774019368', 'upper_storey_height': '3.140808197', 'storeys': '3', 'door_width': '1.589533349', 'door_height': '2.769162726', 'door_local_x': '0.000000000', 'door_local_z': '4.374068977', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=145
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
