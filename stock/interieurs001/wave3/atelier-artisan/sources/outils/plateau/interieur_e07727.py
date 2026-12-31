"""E07727 — Poêlons de voyage ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E07727', 'entrance_id': '107727', 'model': 'Rue6', 'bank': 'ville', 'role_hint': 'Cuivre', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+10', 'plan_x': '2001.350000000', 'plan_z': '2992.250000000', 'game_x': '4835.350097656', 'game_y': '0.379999995', 'game_z': '2774.250000000', 'angle_rad': '0.211708442', 'sx': '0.973333318', 'sy': '1.044376731', 'sz': '1.056896530', 'threshold_x': '4834.213016281', 'threshold_z': '2779.540493774', 'outward_x': '-0.210130504', 'outward_z': '0.977673346', 'shell_width': '16.196266411', 'shell_depth': '10.822620465', 'ground_storey_height': '3.909102104', 'upper_storey_height': '3.248011633', 'storeys': '3', 'door_width': '2.099479967', 'door_height': '2.787441495', 'door_local_x': '0.000000000', 'door_local_z': '5.411310232', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=284
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
