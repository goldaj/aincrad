"""E06275 — Étuis à cuillères pour le voyage ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E06275', 'entrance_id': '106275', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+09', 'plan_x': '-1008.580000000', 'plan_z': '2740.830000000', 'game_x': '1825.420043945', 'game_y': '0.689999998', 'game_z': '2522.830078125', 'angle_rad': '-3.012438289', 'sx': '1.243333389', 'sy': '0.948461890', 'sz': '1.055172455', 'threshold_x': '1826.115859909', 'threshold_z': '2517.472591553', 'outward_x': '0.128795596', 'outward_z': '-0.991671162', 'shell_width': '20.689067593', 'shell_depth': '10.804965937', 'ground_storey_height': '3.544402084', 'upper_storey_height': '2.949716479', 'storeys': '3', 'door_width': '2.809933459', 'door_height': '2.600682503', 'door_local_x': '0.000000000', 'door_local_z': '5.402482969', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=177
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
