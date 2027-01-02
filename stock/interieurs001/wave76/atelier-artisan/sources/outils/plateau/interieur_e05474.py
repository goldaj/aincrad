"""E05474 — Maison-atelier de dessous de plats à quatre branches courbes ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E05474', 'entrance_id': '105474', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+09', 'plan_x': '-1670.230000000', 'plan_z': '2609.900000000', 'game_x': '1163.770019531', 'game_y': '0.859999955', 'game_z': '2391.899902344', 'angle_rad': '-2.563888691', 'sx': '1.010555554', 'sy': '0.950873375', 'sz': '0.966379300', 'threshold_x': '1166.472056580', 'threshold_z': '2387.754985657', 'outward_x': '0.546101944', 'outward_z': '-0.837718728', 'shell_width': '16.815644414', 'shell_depth': '9.895724037', 'ground_storey_height': '3.414586289', 'upper_storey_height': '2.957216196', 'storeys': '3', 'door_width': '2.283855551', 'door_height': '2.607294794', 'door_local_x': '0.000000000', 'door_local_z': '4.947862018', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=86
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
