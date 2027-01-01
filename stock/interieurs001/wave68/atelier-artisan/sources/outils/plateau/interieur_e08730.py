"""E08730 — Maison-atelier de petits gâteaux à trois noix en arc ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E08730', 'entrance_id': '108730', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-1832.640000000', 'plan_z': '3166.980000000', 'game_x': '1001.359985352', 'game_y': '0.159999996', 'game_z': '2948.979980469', 'angle_rad': '0.670206418', 'sx': '0.793333331', 'sy': '0.994262636', 'sz': '0.998275856', 'threshold_x': '998.185191956', 'threshold_z': '2952.985572815', 'outward_x': '-0.621147768', 'outward_z': '0.783693467', 'shell_width': '13.201066634', 'shell_depth': '10.222344770', 'ground_storey_height': '3.715559470', 'upper_storey_height': '3.092156797', 'storeys': '3', 'door_width': '1.792933329', 'door_height': '2.726268147', 'door_local_x': '0.000000000', 'door_local_z': '5.111172385', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=209
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
