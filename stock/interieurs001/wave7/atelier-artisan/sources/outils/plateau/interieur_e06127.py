"""E06127 — Bols à poignées de soupe ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E06127', 'entrance_id': '106127', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+09', 'plan_x': '-723.630000000', 'plan_z': '2715.370000000', 'game_x': '2110.370117188', 'game_y': '0.720519960', 'game_z': '2497.370117188', 'angle_rad': '0.405265452', 'sx': '1.016111121', 'sy': '0.957876086', 'sz': '1.093965541', 'threshold_x': '2108.161810913', 'threshold_z': '2502.517518921', 'outward_x': '-0.394262724', 'outward_z': '0.918997772', 'shell_width': '16.908089059', 'shell_depth': '11.202207141', 'ground_storey_height': '3.579582934', 'upper_storey_height': '2.978994628', 'storeys': '3', 'door_width': '2.296411134', 'door_height': '2.626496228', 'door_local_x': '0.000000000', 'door_local_z': '5.601103570', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=71
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
