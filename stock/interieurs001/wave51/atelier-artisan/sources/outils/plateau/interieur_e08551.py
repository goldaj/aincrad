"""E08551 — Maison-atelier de plateaux avec coupe et tranche oblique ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E08551', 'entrance_id': '108551', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+11', 'plan_x': '-1567.540000000', 'plan_z': '3138.470000000', 'game_x': '1266.459960938', 'game_y': '0.199999988', 'game_z': '2920.469970703', 'angle_rad': '-2.963569075', 'sx': '1.247222280', 'sy': '1.082876205', 'sz': '1.021551740', 'threshold_x': '1267.386175156', 'threshold_z': '2915.322288208', 'outward_x': '0.177084736', 'outward_z': '-0.984195609', 'shell_width': '20.753778731', 'shell_depth': '10.460689814', 'ground_storey_height': '3.888608454', 'upper_storey_height': '3.367744999', 'storeys': '3', 'door_width': '2.818722352', 'door_height': '2.969246555', 'door_local_x': '0.000000000', 'door_local_z': '5.230344907', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=235
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
