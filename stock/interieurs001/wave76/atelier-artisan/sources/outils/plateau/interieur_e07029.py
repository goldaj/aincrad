"""E07029 — Maison-atelier de cadres de tissage à deux bandes croisées ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E07029', 'entrance_id': '107029', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+10', 'plan_x': '-2249.770000000', 'plan_z': '2867.320000000', 'game_x': '584.229980469', 'game_y': '0.532719970', 'game_z': '2649.320068359', 'angle_rad': '3.078411731', 'sx': '1.077777764', 'sy': '1.078774929', 'sz': '1.218103392', 'threshold_x': '583.836202774', 'threshold_z': '2643.095822754', 'outward_x': '-0.063138897', 'outward_z': '-0.998004749', 'shell_width': '17.934221989', 'shell_depth': '12.473378729', 'ground_storey_height': '3.873880770', 'upper_storey_height': '3.354990029', 'storeys': '3', 'door_width': '2.435777746', 'door_height': '2.958000855', 'door_local_x': '0.000000000', 'door_local_z': '6.236689365', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=155
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
