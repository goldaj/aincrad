"""E07235 — Maison-atelier de préparation des plis à rabat double croisé ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E07235', 'entrance_id': '107235', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+10', 'plan_x': '-388.880000000', 'plan_z': '2904.350000000', 'game_x': '2445.120117188', 'game_y': '0.489999980', 'game_z': '2686.350097656', 'angle_rad': '-2.829527776', 'sx': '1.332222215', 'sy': '1.016175389', 'sz': '1.193965481', 'threshold_x': '2446.996989288', 'threshold_z': '2680.532247314', 'outward_x': '0.307024437', 'outward_z': '-0.951701631', 'shell_width': '22.168177659', 'shell_depth': '12.226206522', 'ground_storey_height': '3.797447430', 'upper_storey_height': '3.160305461', 'storeys': '3', 'door_width': '3.010822206', 'door_height': '2.786352917', 'door_local_x': '0.000000000', 'door_local_z': '6.113103261', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=200
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
