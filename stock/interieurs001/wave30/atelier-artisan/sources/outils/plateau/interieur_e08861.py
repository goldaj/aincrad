"""E08861 — Maison-atelier de montage des petites trousses de carnet à rabat arrondi ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E08861', 'entrance_id': '108861', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+11', 'plan_x': '-1865.670000000', 'plan_z': '3186.550000000', 'game_x': '968.330017090', 'game_y': '0.140000001', 'game_z': '2968.550048828', 'angle_rad': '-0.538957670', 'sx': '0.771111115', 'sy': '1.148368359', 'sz': '1.212068925', 'threshold_x': '971.515088806', 'threshold_z': '2973.876134033', 'outward_x': '0.513241697', 'outward_z': '0.858244115', 'shell_width': '12.831288961', 'shell_depth': '12.411585789', 'ground_storey_height': '4.123790776', 'upper_storey_height': '3.571425595', 'storeys': '3', 'door_width': '1.742711121', 'door_height': '3.148826039', 'door_local_x': '0.000000000', 'door_local_z': '6.205792895', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=265
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
