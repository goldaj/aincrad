"""E08769 — Maison-atelier de figurines de petits canards ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E08769', 'entrance_id': '108769', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+11', 'plan_x': '1418.970000000', 'plan_z': '3172.900000000', 'game_x': '4252.970214844', 'game_y': '0.159999996', 'game_z': '2954.899902344', 'angle_rad': '-0.282743334', 'sx': '0.750555584', 'sy': '1.073965311', 'sz': '1.187931045', 'threshold_x': '4254.667096405', 'threshold_z': '2960.740607300', 'outward_x': '0.278991102', 'outward_z': '0.960293687', 'shell_width': '12.489244917', 'shell_depth': '12.164413906', 'ground_storey_height': '4.013408367', 'upper_storey_height': '3.340032117', 'storeys': '3', 'door_width': '1.696255620', 'door_height': '2.944812883', 'door_local_x': '0.000000000', 'door_local_z': '6.082206953', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=292
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
