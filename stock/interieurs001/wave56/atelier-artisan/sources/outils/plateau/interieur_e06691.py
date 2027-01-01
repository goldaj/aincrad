"""E06691 — Maison-atelier de cahiers à fermoir de coin ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E06691', 'entrance_id': '106691', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+10', 'plan_x': '-2009.890000000', 'plan_z': '2809.310000000', 'game_x': '824.109985352', 'game_y': '0.610000014', 'game_z': '2591.310058594', 'angle_rad': '-0.203156323', 'sx': '0.850555530', 'sy': '1.056692123', 'sz': '1.071551745', 'threshold_x': '825.216919861', 'threshold_z': '2596.683574829', 'outward_x': '0.201761742', 'outward_z': '0.979434633', 'shell_width': '14.153244017', 'shell_depth': '10.972689869', 'ground_storey_height': '3.948858465', 'upper_storey_height': '3.286312504', 'storeys': '3', 'door_width': '1.922255498', 'door_height': '2.897449802', 'door_local_x': '0.000000000', 'door_local_z': '5.486344934', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=227
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
