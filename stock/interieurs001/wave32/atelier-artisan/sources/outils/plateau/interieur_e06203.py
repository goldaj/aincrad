"""E06203 — Maison-atelier de couture des petits coussins à couture en croix ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E06203', 'entrance_id': '106203', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '693.660000000', 'plan_z': '2727.580000000', 'game_x': '3527.659912109', 'game_y': '0.709999979', 'game_z': '2509.580078125', 'angle_rad': '-2.472258896', 'sx': '1.046666649', 'sy': '0.999470592', 'sz': '0.824999990', 'threshold_x': '3530.280750427', 'threshold_z': '2506.267468567', 'outward_x': '0.620463634', 'outward_z': '-0.784235219', 'shell_width': '17.416533034', 'shell_depth': '8.447999899', 'ground_storey_height': '3.826972895', 'upper_storey_height': '3.108353540', 'storeys': '2', 'door_width': '2.365466626', 'door_height': '2.740548362', 'door_local_x': '0.000000000', 'door_local_z': '4.223999949', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=191
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
