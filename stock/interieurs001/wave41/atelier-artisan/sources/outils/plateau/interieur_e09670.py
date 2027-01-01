"""E09670 — Maison-atelier de montage des plateaux de repas avec coupe et deux morceaux ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E09670', 'entrance_id': '109670', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+12', 'plan_x': '-1758.700000000', 'plan_z': '3302.910000000', 'game_x': '1075.300048828', 'game_y': '0.000000000', 'game_z': '3084.909912109', 'angle_rad': '2.675938807', 'sx': '0.910555548', 'sy': '1.067649245', 'sz': '0.869827606', 'threshold_x': '1073.300387878', 'threshold_z': '3080.930568848', 'outward_x': '-0.449007128', 'outward_z': '-0.893528175', 'shell_width': '15.151644322', 'shell_depth': '8.907034682', 'ground_storey_height': '4.088028960', 'upper_storey_height': '3.320389153', 'storeys': '2', 'door_width': '2.057855539', 'door_height': '2.927494231', 'door_local_x': '0.000000000', 'door_local_z': '4.453517341', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=375
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
