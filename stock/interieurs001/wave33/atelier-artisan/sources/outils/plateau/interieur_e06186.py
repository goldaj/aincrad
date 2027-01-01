"""E06186 — Maison-atelier de décoration des petits pots à cannelure double ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E06186', 'entrance_id': '106186', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+09', 'plan_x': '1358.720000000', 'plan_z': '2726.050000000', 'game_x': '4192.720214844', 'game_y': '0.709999979', 'game_z': '2508.050048828', 'angle_rad': '2.974390120', 'sx': '1.126111168', 'sy': '1.085414410', 'sz': '0.852586221', 'threshold_x': '4191.993731461', 'threshold_z': '2503.745684204', 'outward_x': '-0.166424551', 'outward_z': '-0.986054192', 'shell_width': '18.738489830', 'shell_depth': '8.730482901', 'ground_storey_height': '4.156051775', 'upper_storey_height': '3.375638814', 'storeys': '2', 'door_width': '2.545011239', 'door_height': '2.976206311', 'door_local_x': '0.000000000', 'door_local_z': '4.365241451', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=163
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
