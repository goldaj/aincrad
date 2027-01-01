"""E05164 — Maison-atelier de montage de petites tables à jambes en arc ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E05164', 'entrance_id': '105164', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+09', 'plan_x': '-392.470000000', 'plan_z': '2560.080000000', 'game_x': '2441.530029297', 'game_y': '0.919999957', 'game_z': '2342.080078125', 'angle_rad': '0.632332764', 'sx': '0.905555540', 'sy': '1.055167317', 'sz': '0.988793086', 'threshold_x': '2438.537878113', 'threshold_z': '2346.163845825', 'outward_x': '-0.591028090', 'outward_z': '0.806650976', 'shell_width': '15.068444189', 'shell_depth': '10.125241200', 'ground_storey_height': '3.789105837', 'upper_storey_height': '3.281570357', 'storeys': '3', 'door_width': '2.046555521', 'door_height': '2.893268784', 'door_local_x': '0.000000000', 'door_local_z': '5.062620600', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=23
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
