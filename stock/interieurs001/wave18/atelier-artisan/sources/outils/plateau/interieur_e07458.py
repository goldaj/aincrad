"""E07458 — Atelier des pains de table à motif de feuille ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E07458', 'entrance_id': '107458', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+10', 'plan_x': '822.480000000', 'plan_z': '2940.930000000', 'game_x': '3656.479980469', 'game_y': '0.448279977', 'game_z': '2722.929931641', 'angle_rad': '2.936691002', 'sx': '0.713888901', 'sy': '1.051226258', 'sz': '1.084482723', 'threshold_x': '3655.350197906', 'threshold_z': '2717.493533936', 'outward_x': '-0.203470870', 'outward_z': '-0.979081000', 'shell_width': '11.879111308', 'shell_depth': '11.105103087', 'ground_storey_height': '3.928432527', 'upper_storey_height': '3.269313663', 'storeys': '3', 'door_width': '1.613388916', 'door_height': '2.882462400', 'door_local_x': '0.000000000', 'door_local_z': '5.552551544', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=284
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
