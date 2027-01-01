"""E06350 — Maison-atelier de montage de pots à deux anses hautes en crochet ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E06350', 'entrance_id': '106350', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+09', 'plan_x': '1015.760000000', 'plan_z': '2752.020000000', 'game_x': '3849.760009766', 'game_y': '0.680000007', 'game_z': '2534.020019531', 'angle_rad': '-0.154287100', 'sx': '1.424444485', 'sy': '1.015589118', 'sz': '0.968103421', 'threshold_x': '3850.521732559', 'threshold_z': '2538.917830200', 'outward_x': '0.153675707', 'outward_z': '0.988121337', 'shell_width': '23.702756236', 'shell_depth': '9.913379033', 'ground_storey_height': '3.795256534', 'upper_storey_height': '3.158482157', 'storeys': '3', 'door_width': '3.219244537', 'door_height': '2.784745362', 'door_local_x': '0.000000000', 'door_local_z': '4.956689517', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=122
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
