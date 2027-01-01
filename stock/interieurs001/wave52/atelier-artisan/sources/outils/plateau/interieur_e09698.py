"""E09698 — Maison-atelier de plateaux avec pot et petit pain oblong ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E09698', 'entrance_id': '109698', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+12', 'plan_x': '1895.740000000', 'plan_z': '3306.930000000', 'game_x': '4729.740234375', 'game_y': '-0.010000000', 'game_z': '3088.929931641', 'angle_rad': '-2.651329666', 'sx': '1.362777767', 'sy': '1.064716578', 'sz': '0.830172423', 'threshold_x': '4731.741607819', 'threshold_z': '3085.180117187', 'outward_x': '0.470857915', 'outward_z': '-0.882209059', 'shell_width': '22.676622036', 'shell_depth': '8.500965614', 'ground_storey_height': '4.076799775', 'upper_storey_height': '3.311268556', 'storeys': '2', 'door_width': '3.079877753', 'door_height': '2.919452856', 'door_local_x': '0.000000000', 'door_local_z': '4.250482807', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=403
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
