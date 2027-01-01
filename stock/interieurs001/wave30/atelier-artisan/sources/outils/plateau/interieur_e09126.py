"""E09126 — Maison-atelier de montage des petites broches à trois perles ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E09126', 'entrance_id': '109126', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+11', 'plan_x': '-2441.730000000', 'plan_z': '3226.030000000', 'game_x': '392.269989014', 'game_y': '0.089999996', 'game_z': '3008.030029297', 'angle_rad': '-2.761983537', 'sx': '0.905555559', 'sy': '0.964301169', 'sz': '0.902586198', 'threshold_x': '393.982424316', 'threshold_z': '3003.737776184', 'outward_x': '0.370557442', 'outward_z': '-0.928809551', 'shell_width': '15.068444508', 'shell_depth': '9.242482664', 'ground_storey_height': '3.692309176', 'upper_storey_height': '2.998976635', 'storeys': '2', 'door_width': '2.046555564', 'door_height': '2.644113805', 'door_local_x': '0.000000000', 'door_local_z': '4.621241332', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=283
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
