"""E05084 — Maison-atelier de montage de petits tréteaux de table ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E05084', 'entrance_id': '105084', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+09', 'plan_x': '-1166.320000000', 'plan_z': '2547.050000000', 'game_x': '1667.680053711', 'game_y': '0.930000007', 'game_z': '2329.050048828', 'angle_rad': '-0.705811169', 'sx': '1.422222171', 'sy': '1.082087398', 'sz': '0.925862095', 'threshold_x': '1670.754929810', 'threshold_z': '2332.657909851', 'outward_x': '0.648651412', 'outward_z': '0.761085636', 'shell_width': '23.665776925', 'shell_depth': '9.480827851', 'ground_storey_height': '3.885775845', 'upper_storey_height': '3.365291806', 'storeys': '3', 'door_width': '3.214222106', 'door_height': '2.967083644', 'door_local_x': '0.000000000', 'door_local_z': '4.740413925', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=40
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
