"""E05571 — Maison-atelier de montage des petits pots verseurs à bec latéral ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E05571', 'entrance_id': '105571', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+09', 'plan_x': '2053.220000000', 'plan_z': '2624.370000000', 'game_x': '4887.220214844', 'game_y': '0.834519982', 'game_z': '2406.370117188', 'angle_rad': '-2.908067601', 'sx': '1.398333389', 'sy': '0.960647285', 'sz': '0.976724158', 'threshold_x': '4888.377447968', 'threshold_z': '2401.505028381', 'outward_x': '0.231408325', 'outward_z': '-0.972856715', 'shell_width': '23.268267596', 'shell_depth': '10.001655382', 'ground_storey_height': '3.449684400', 'upper_storey_height': '2.987613056', 'storeys': '3', 'door_width': '3.160233460', 'door_height': '2.634094855', 'door_local_x': '0.000000000', 'door_local_z': '5.000827691', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=119
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
