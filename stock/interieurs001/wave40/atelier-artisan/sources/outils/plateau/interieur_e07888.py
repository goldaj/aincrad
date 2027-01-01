"""E07888 — Maison-atelier de fabrication des petits treillages en losange ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E07888', 'entrance_id': '107888', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+10', 'plan_x': '-2303.750000000', 'plan_z': '3022.370000000', 'game_x': '530.250000000', 'game_y': '0.342519999', 'game_z': '2804.370117188', 'angle_rad': '-3.115587247', 'sx': '1.418333282', 'sy': '1.078016162', 'sz': '0.971551738', 'threshold_x': '530.379345274', 'threshold_z': '2799.397454224', 'outward_x': '0.026002476', 'outward_z': '-0.999661878', 'shell_width': '23.601065813', 'shell_depth': '9.948689794', 'ground_storey_height': '4.028546397', 'upper_storey_height': '3.352630264', 'storeys': '3', 'door_width': '3.205433217', 'door_height': '2.955920316', 'door_local_x': '0.000000000', 'door_local_z': '4.974344897', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=218
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
