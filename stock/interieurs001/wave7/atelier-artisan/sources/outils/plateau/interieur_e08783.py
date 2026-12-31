"""E08783 — Feuillets pliés et rubans ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E08783', 'entrance_id': '108783', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+11', 'plan_x': '1833.180000000', 'plan_z': '3174.780000000', 'game_x': '4667.180175781', 'game_y': '0.152879998', 'game_z': '2956.780029297', 'angle_rad': '-2.739643311', 'sx': '1.063888868', 'sy': '1.112297535', 'sz': '0.843103453', 'threshold_x': '4668.868921051', 'threshold_z': '2952.807379150', 'outward_x': '0.391213064', 'outward_z': '-0.920300135', 'shell_width': '17.703110757', 'shell_depth': '8.633379355', 'ground_storey_height': '3.994260448', 'upper_storey_height': '3.459245334', 'storeys': '3', 'door_width': '2.404388841', 'door_height': '3.049919841', 'door_local_x': '0.000000000', 'door_local_z': '4.316689678', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=273
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
