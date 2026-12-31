"""E07167 — Pendeloques en bois des logis ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E07167', 'entrance_id': '107167', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+10', 'plan_x': '-1207.040000000', 'plan_z': '2892.550000000', 'game_x': '1626.959960938', 'game_y': '0.509999990', 'game_z': '2674.550048828', 'angle_rad': '-0.331438038', 'sx': '0.836111112', 'sy': '1.021038055', 'sz': '1.112068948', 'threshold_x': '1628.812738953', 'threshold_z': '2679.933959351', 'outward_x': '0.325403138', 'outward_z': '0.945575379', 'shell_width': '13.912888898', 'shell_depth': '11.387586028', 'ground_storey_height': '3.909554714', 'upper_storey_height': '3.175428352', 'storeys': '2', 'door_width': '1.889611112', 'door_height': '2.799686348', 'door_local_x': '0.000000000', 'door_local_z': '5.693793014', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=207
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
