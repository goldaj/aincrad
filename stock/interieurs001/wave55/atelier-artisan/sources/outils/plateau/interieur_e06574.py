"""E06574 — Maison-atelier de vases à anses verticales étroites ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E06574', 'entrance_id': '106574', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+10', 'plan_x': '2323.340000000', 'plan_z': '2789.040000000', 'game_x': '5157.339843750', 'game_y': '0.629999995', 'game_z': '2571.040039062', 'angle_rad': '0.231779743', 'sx': '1.118888835', 'sy': '1.076461673', 'sz': '1.065517253', 'threshold_x': '5156.086672592', 'threshold_z': '2576.349603882', 'outward_x': '-0.229710038', 'outward_z': '0.973259112', 'shell_width': '18.618310217', 'shell_depth': '10.910896667', 'ground_storey_height': '4.121771745', 'upper_storey_height': '3.347795802', 'storeys': '2', 'door_width': '2.528688767', 'door_height': '2.951657907', 'door_local_x': '0.000000000', 'door_local_z': '5.455448334', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=152
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
