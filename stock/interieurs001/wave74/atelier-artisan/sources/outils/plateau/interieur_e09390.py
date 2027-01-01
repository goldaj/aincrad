"""E09390 — Maison-atelier de broches à trois perles et rayons ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E09390', 'entrance_id': '109390', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+21_+11', 'plan_x': '2583.000000000', 'plan_z': '3263.380000000', 'game_x': '5417.000000000', 'game_y': '0.048479997', 'game_z': '3045.379882812', 'angle_rad': '0.588001430', 'sx': '0.817222199', 'sy': '1.009321928', 'sz': '1.073275863', 'threshold_x': '5413.951832275', 'threshold_z': '3049.952146301', 'outward_x': '-0.554699220', 'outward_z': '0.832050945', 'shell_width': '13.598577387', 'shell_depth': '10.990344833', 'ground_storey_height': '3.624475044', 'upper_storey_height': '3.138991196', 'storeys': '3', 'door_width': '1.846922169', 'door_height': '2.767560727', 'door_local_x': '0.000000000', 'door_local_z': '5.495172417', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=342
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
