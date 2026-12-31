"""E09674 — Atelier des boîtes de couture à doubles cases ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E09674', 'entrance_id': '109674', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+12', 'plan_x': '1711.540000000', 'plan_z': '3304.240000000', 'game_x': '4545.540039062', 'game_y': '-0.004960000', 'game_z': '3086.239990234', 'angle_rad': '-2.648188061', 'sx': '0.849444437', 'sy': '0.977741003', 'sz': '1.236206949', 'threshold_x': '4548.537804871', 'threshold_z': '3080.665544434', 'outward_x': '0.473627139', 'outward_z': '-0.880725459', 'shell_width': '14.134755428', 'shell_depth': '12.658759153', 'ground_storey_height': '3.743770301', 'upper_storey_height': '3.040774519', 'storeys': '2', 'door_width': '1.919744427', 'door_height': '2.680965830', 'door_local_x': '0.000000000', 'door_local_z': '6.329379577', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=379
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
