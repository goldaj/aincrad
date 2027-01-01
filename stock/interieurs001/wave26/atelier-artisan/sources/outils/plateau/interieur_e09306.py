"""E09306 — Maison-atelier d’ssemblage des petits étuis à rabat double ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E09306', 'entrance_id': '109306', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+11', 'plan_x': '-2023.490000000', 'plan_z': '3252.020000000', 'game_x': '810.510009766', 'game_y': '0.059999999', 'game_z': '3034.020019531', 'angle_rad': '2.657089251', 'sx': '1.301111078', 'sy': '0.980523467', 'sz': '1.131896542', 'threshold_x': '807.810733948', 'threshold_z': '3028.891712646', 'outward_x': '-0.465768974', 'outward_z': '-0.884906358', 'shell_width': '21.650488338', 'shell_depth': '11.590620595', 'ground_storey_height': '3.952490096', 'upper_storey_height': '3.049427983', 'storeys': '2', 'door_width': '2.940511036', 'door_height': '2.688595347', 'door_local_x': '0.000000000', 'door_local_z': '5.795310298', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=333
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
