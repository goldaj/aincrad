"""E07909 — Maison-atelier de pots à fleurs à tige spiralée ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E07909', 'entrance_id': '107909', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+10', 'plan_x': '-2168.540000000', 'plan_z': '3024.880000000', 'game_x': '665.460021973', 'game_y': '0.340000004', 'game_z': '2806.879882812', 'angle_rad': '-0.022514747', 'sx': '1.162777798', 'sy': '1.034924984', 'sz': '1.188793116', 'threshold_x': '665.597049122', 'threshold_z': '2812.964960938', 'outward_x': '0.022512845', 'outward_z': '0.999746554', 'shell_width': '19.348622555', 'shell_depth': '12.173241512', 'ground_storey_height': '3.716415617', 'upper_storey_height': '3.218616700', 'storeys': '3', 'door_width': '2.627877823', 'door_height': '2.837764306', 'door_local_x': '0.000000000', 'door_local_z': '6.086620756', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=228
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
