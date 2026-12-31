"""E08628 — Petits bougeoirs à motifs floraux ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E08628', 'entrance_id': '108628', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+11', 'plan_x': '1832.350000000', 'plan_z': '3150.620000000', 'game_x': '4666.350097656', 'game_y': '0.189520001', 'game_z': '2932.620117188', 'angle_rad': '0.472286128', 'sx': '1.343333292', 'sy': '1.000714898', 'sz': '1.062068984', 'threshold_x': '4663.876318817', 'threshold_z': '2937.462638550', 'outward_x': '-0.454923340', 'outward_z': '0.890530603', 'shell_width': '22.353065977', 'shell_depth': '10.875586401', 'ground_storey_height': '4.033881754', 'upper_storey_height': '3.112223333', 'storeys': '2', 'door_width': '3.035933240', 'door_height': '2.743960251', 'door_local_x': '0.000000000', 'door_local_z': '5.437793200', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=345
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
