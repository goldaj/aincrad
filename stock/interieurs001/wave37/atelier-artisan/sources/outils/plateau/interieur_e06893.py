"""E06893 — Maison-atelier de montage des bobines de laine dans un cadre incliné ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E06893', 'entrance_id': '106893', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+10', 'plan_x': '1138.720000000', 'plan_z': '2843.490000000', 'game_x': '3972.719970703', 'game_y': '0.568040013', 'game_z': '2625.489990234', 'angle_rad': '2.959205747', 'sx': '1.328333314', 'sy': '1.032804489', 'sz': '1.093103441', 'threshold_x': '3971.704857635', 'threshold_z': '2619.986129761', 'outward_x': '-0.181377404', 'outward_z': '-0.983413564', 'shell_width': '22.103466339', 'shell_depth': '11.193379231', 'ground_storey_height': '4.163234896', 'upper_storey_height': '3.212021961', 'storeys': '2', 'door_width': '3.002033289', 'door_height': '2.831949909', 'door_local_x': '0.000000000', 'door_local_z': '5.596689616', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=127
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
