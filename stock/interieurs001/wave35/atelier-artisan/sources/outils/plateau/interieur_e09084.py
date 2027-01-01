"""E09084 — Maison-atelier de préparation des galettes à noix centrale ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E09084', 'entrance_id': '109084', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+11', 'plan_x': '-1923.530000000', 'plan_z': '3220.640000000', 'game_x': '910.469970703', 'game_y': '0.099999994', 'game_z': '3002.639892578', 'angle_rad': '-0.508414425', 'sx': '1.202222205', 'sy': '0.995637655', 'sz': '0.991379302', 'threshold_x': '912.940863953', 'threshold_z': '3007.073746643', 'outward_x': '0.486792832', 'outward_z': '0.873517452', 'shell_width': '20.004977490', 'shell_depth': '10.151724055', 'ground_storey_height': '4.013415388', 'upper_storey_height': '3.096433108', 'storeys': '2', 'door_width': '2.717022183', 'door_height': '2.730038451', 'door_local_x': '0.000000000', 'door_local_z': '5.075862027', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=272
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
