"""E08124 — Aiguières de cuivre ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E08124', 'entrance_id': '108124', 'model': 'Rue6', 'bank': 'ville', 'role_hint': 'Cuivre', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+11', 'plan_x': '-522.130000000', 'plan_z': '3065.320000000', 'game_x': '2311.870117188', 'game_y': '0.290719986', 'game_z': '2847.320068359', 'angle_rad': '-2.848900930', 'sx': '0.928333306', 'sy': '1.104057312', 'sz': '0.861206896', 'threshold_x': '2313.142357635', 'threshold_z': '2843.098216858', 'outward_x': '0.288530513', 'outward_z': '-0.957470701', 'shell_width': '15.447466204', 'shell_depth': '8.818758611', 'ground_storey_height': '4.132486519', 'upper_storey_height': '3.433618240', 'storeys': '3', 'door_width': '2.002414940', 'door_height': '2.946728966', 'door_local_x': '0.000000000', 'door_local_z': '4.409379305', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=315
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
