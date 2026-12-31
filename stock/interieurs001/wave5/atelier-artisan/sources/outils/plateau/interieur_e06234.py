"""E06234 — Tasses et brosses de toilette ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E06234', 'entrance_id': '106234', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+09', 'plan_x': '1965.770000000', 'plan_z': '2733.280000000', 'game_x': '4799.770019531', 'game_y': '0.699999988', 'game_z': '2515.280029297', 'angle_rad': '-2.903878791', 'sx': '1.298888838', 'sy': '1.001630783', 'sz': '1.014655153', 'threshold_x': '4800.993353424', 'threshold_z': '2510.231085205', 'outward_x': '0.235481395', 'outward_z': '-0.971878857', 'shell_width': '21.613510266', 'shell_depth': '10.390068769', 'ground_storey_height': '3.743094236', 'upper_storey_height': '3.115071735', 'storeys': '3', 'door_width': '2.935488774', 'door_height': '2.746471607', 'door_local_x': '0.000000000', 'door_local_z': '5.195034384', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=103
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
