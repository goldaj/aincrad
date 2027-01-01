"""E06633 — Maison-atelier de couture des petits coussins à bourrelet ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E06633', 'entrance_id': '106633', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+10', 'plan_x': '1021.000000000', 'plan_z': '2799.540000000', 'game_x': '3855.000000000', 'game_y': '0.620000005', 'game_z': '2581.540039062', 'angle_rad': '3.007376836', 'sx': '1.014999985', 'sy': '1.028889060', 'sz': '0.868965544', 'threshold_x': '3854.404651108', 'threshold_z': '2577.130948181', 'outward_x': '-0.133813222', 'outward_z': '-0.991006570', 'shell_width': '16.889599750', 'shell_depth': '8.898207169', 'ground_storey_height': '3.694740615', 'upper_storey_height': '3.199844977', 'storeys': '3', 'door_width': '2.293899966', 'door_height': '2.821213803', 'door_local_x': '0.000000000', 'door_local_z': '4.449103584', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=136
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
