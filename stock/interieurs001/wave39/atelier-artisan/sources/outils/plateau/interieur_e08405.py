"""E08405 — Maison-atelier de montage des petites housses à double pli latéral ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E08405', 'entrance_id': '108405', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+11', 'plan_x': '612.970000000', 'plan_z': '3114.460000000', 'game_x': '3446.969970703', 'game_y': '0.229999989', 'game_z': '2896.459960938', 'angle_rad': '2.933898475', 'sx': '1.213333292', 'sy': '1.014691234', 'sz': '0.820689641', 'threshold_x': '3446.103514938', 'threshold_z': '2892.348333740', 'outward_x': '-0.206204183', 'outward_z': '-0.978508986', 'shell_width': '20.189865973', 'shell_depth': '8.403861922', 'ground_storey_height': '3.643756220', 'upper_storey_height': '3.155689737', 'storeys': '3', 'door_width': '2.742133239', 'door_height': '2.782283363', 'door_local_x': '0.000000000', 'door_local_z': '4.201930961', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=294
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
