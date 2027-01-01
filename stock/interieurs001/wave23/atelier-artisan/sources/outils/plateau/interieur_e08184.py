"""E08184 — Maison-atelier de montage des supports de fleurs sèches ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E08184', 'entrance_id': '108184', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+11', 'plan_x': '1276.960000000', 'plan_z': '3076.370000000', 'game_x': '4110.959960938', 'game_y': '0.276519984', 'game_z': '2858.370117188', 'angle_rad': '-0.184830372', 'sx': '1.395555525', 'sy': '0.954404831', 'sz': '1.118965530', 'threshold_x': '4112.012854385', 'threshold_z': '2864.001639404', 'outward_x': '0.183779798', 'outward_z': '0.982967439', 'shell_width': '23.222043944', 'shell_depth': '11.458207031', 'ground_storey_height': '3.654416098', 'upper_storey_height': '2.968199024', 'storeys': '2', 'door_width': '3.153955488', 'door_height': '2.616978046', 'door_local_x': '0.000000000', 'door_local_z': '5.729103515', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=212
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
