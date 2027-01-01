"""E08419 — Maison-atelier de préparation des roulés à deux bandes ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E08419', 'entrance_id': '108419', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+05_+11', 'plan_x': '-1389.660000000', 'plan_z': '3117.530000000', 'game_x': '1444.339965820', 'game_y': '0.221880004', 'game_z': '2899.530029297', 'angle_rad': '2.831447644', 'sx': '1.199444418', 'sy': '0.991970301', 'sz': '0.840517219', 'threshold_x': '1443.026567535', 'threshold_z': '2895.431901550', 'outward_x': '-0.305196731', 'outward_z': '-0.952289323', 'shell_width': '19.958755111', 'shell_depth': '8.606896324', 'ground_storey_height': '3.562165350', 'upper_storey_height': '3.085027635', 'storeys': '3', 'door_width': '2.710744384', 'door_height': '2.719982564', 'door_local_x': '0.000000000', 'door_local_z': '4.303448162', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=286
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
