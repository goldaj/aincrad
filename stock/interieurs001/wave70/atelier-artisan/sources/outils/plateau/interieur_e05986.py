"""E05986 — Maison-atelier de compotiers à pied large et trois grains ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E05986', 'entrance_id': '105986', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+09', 'plan_x': '1321.380000000', 'plan_z': '2692.550000000', 'game_x': '4155.379882812', 'game_y': '0.751800001', 'game_z': '2474.550048828', 'angle_rad': '2.981022363', 'sx': '1.159999995', 'sy': '1.083317280', 'sz': '0.902586224', 'threshold_x': '4154.641033249', 'threshold_z': '2469.988253784', 'outward_x': '-0.159881188', 'outward_z': '-0.987136265', 'shell_width': '19.302399924', 'shell_depth': '9.242482935', 'ground_storey_height': '4.048356675', 'upper_storey_height': '3.369116740', 'storeys': '3', 'door_width': '2.621599990', 'door_height': '2.970455981', 'door_local_x': '0.000000000', 'door_local_z': '4.621241467', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=157
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
