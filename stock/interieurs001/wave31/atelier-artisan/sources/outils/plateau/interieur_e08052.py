"""E08052 — Maison-atelier de finition des étuis à rabat triangulaire ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E08052', 'entrance_id': '108052', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+11', 'plan_x': '813.640000000', 'plan_z': '3052.700000000', 'game_x': '3647.639892578', 'game_y': '0.310000002', 'game_z': '2834.699951172', 'angle_rad': '-0.209614036', 'sx': '0.977222249', 'sy': '1.059848666', 'sz': '1.252586192', 'threshold_x': '3648.974375305', 'threshold_z': '2840.972814941', 'outward_x': '0.208082400', 'outward_z': '0.978111300', 'shell_width': '16.260978216', 'shell_depth': '12.826482607', 'ground_storey_height': '3.805916560', 'upper_storey_height': '3.296129352', 'storeys': '3', 'door_width': '2.208522282', 'door_height': '2.906105043', 'door_local_x': '0.000000000', 'door_local_z': '6.413241304', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=243
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
