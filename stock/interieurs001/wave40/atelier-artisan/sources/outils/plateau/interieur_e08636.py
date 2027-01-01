"""E08636 — Maison-atelier de montage des étuis à couvercle traversant ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E08636', 'entrance_id': '108636', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+21_+11', 'plan_x': '2607.600000000', 'plan_z': '3151.480000000', 'game_x': '5441.600097656', 'game_y': '0.186079994', 'game_z': '2933.479980469', 'angle_rad': '-2.577153162', 'sx': '0.711666650', 'sy': '1.048828244', 'sz': '1.032758627', 'threshold_x': '5444.428724976', 'threshold_z': '2929.012442627', 'outward_x': '0.534942333', 'outward_z': '-0.844888573', 'shell_width': '11.842133057', 'shell_depth': '10.575448337', 'ground_storey_height': '3.919471149', 'upper_storey_height': '3.261855839', 'storeys': '3', 'door_width': '1.608366629', 'door_height': '2.875887046', 'door_local_x': '0.000000000', 'door_local_z': '5.287724168', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=245
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
