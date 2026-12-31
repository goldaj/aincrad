"""E06459 — Atelier des mitaines de voyage pliées ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E06459', 'entrance_id': '106459', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+09', 'plan_x': '1370.430000000', 'plan_z': '2770.900000000', 'game_x': '4204.430175781', 'game_y': '0.658399940', 'game_z': '2552.899902344', 'angle_rad': '2.999173775', 'sx': '1.217222167', 'sy': '0.995047808', 'sz': '1.033620635', 'threshold_x': '4203.679020844', 'threshold_z': '2547.661344604', 'outward_x': '-0.141937917', 'outward_z': '-0.989875562', 'shell_width': '20.254576863', 'shell_depth': '10.584275304', 'ground_storey_height': '3.573216677', 'upper_storey_height': '3.094598682', 'storeys': '3', 'door_width': '2.750922098', 'door_height': '2.728421089', 'door_local_x': '0.000000000', 'door_local_z': '5.292137652', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=156
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
