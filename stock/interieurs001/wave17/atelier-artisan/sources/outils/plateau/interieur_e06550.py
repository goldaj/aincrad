"""E06550 — Atelier des potiers de petites tasses hautes ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E06550', 'entrance_id': '106550', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+10', 'plan_x': '-1400.150000000', 'plan_z': '2785.770000000', 'game_x': '1433.849975586', 'game_y': '0.629999995', 'game_z': '2567.770019531', 'angle_rad': '0.295658784', 'sx': '0.768888879', 'sy': '0.978368700', 'sz': '1.189655148', 'threshold_x': '1432.075230255', 'threshold_z': '2573.596766357', 'outward_x': '-0.291370113', 'outward_z': '0.956610400', 'shell_width': '12.794310950', 'shell_depth': '12.182068718', 'ground_storey_height': '3.943804228', 'upper_storey_height': '3.042726656', 'storeys': '2', 'door_width': '1.737688867', 'door_height': '2.682686974', 'door_local_x': '0.000000000', 'door_local_z': '6.091034359', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=139
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
