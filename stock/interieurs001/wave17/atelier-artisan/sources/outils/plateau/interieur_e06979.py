"""E06979 — Atelier des carnets de marché à deux rubans ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E06979', 'entrance_id': '106979', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+10', 'plan_x': '1756.470000000', 'plan_z': '2858.670000000', 'game_x': '4590.470214844', 'game_y': '0.550000012', 'game_z': '2640.669921875', 'angle_rad': '0.252898206', 'sx': '0.825555551', 'sy': '0.998246491', 'sz': '1.193965486', 'threshold_x': '4588.940648956', 'threshold_z': '2646.588575439', 'outward_x': '-0.250211025', 'outward_z': '0.968191326', 'shell_width': '13.737244370', 'shell_depth': '12.226206578', 'ground_storey_height': '3.822285814', 'upper_storey_height': '3.104546587', 'storeys': '2', 'door_width': '1.865755545', 'door_height': '2.737191878', 'door_local_x': '0.000000000', 'door_local_z': '6.113103289', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=224
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
