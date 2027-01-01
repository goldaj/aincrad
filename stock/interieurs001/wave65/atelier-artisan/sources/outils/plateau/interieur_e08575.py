"""E08575 — Maison-atelier de pochettes à insert en deux arcs superposés ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E08575', 'entrance_id': '108575', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+11', 'plan_x': '-744.380000000', 'plan_z': '3142.460000000', 'game_x': '2089.620117188', 'game_y': '0.199999988', 'game_z': '2924.459960938', 'angle_rad': '0.368613550', 'sx': '1.256666659', 'sy': '1.147388458', 'sz': '1.109482719', 'threshold_x': '2087.573286896', 'threshold_z': '2929.758937378', 'outward_x': '-0.360322459', 'outward_z': '0.932827811', 'shell_width': '20.910933203', 'shell_depth': '11.361103038', 'ground_storey_height': '4.120271954', 'upper_storey_height': '3.568378105', 'storeys': '3', 'door_width': '2.840066649', 'door_height': '3.146139153', 'door_local_x': '0.000000000', 'door_local_z': '5.680551519', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=281
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
