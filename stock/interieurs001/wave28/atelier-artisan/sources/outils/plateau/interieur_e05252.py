"""E05252 — Maison-atelier de montage des petits porte-bobines de traverse ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E05252', 'entrance_id': '105252', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+09', 'plan_x': '-1358.630000000', 'plan_z': '2573.320000000', 'game_x': '1475.369995117', 'game_y': '0.899999976', 'game_z': '2355.320068359', 'angle_rad': '-2.705260321', 'sx': '1.251666672', 'sy': '1.029254436', 'sz': '1.256896534', 'threshold_x': '1478.089674683', 'threshold_z': '2349.487696533', 'outward_x': '0.422618279', 'outward_z': '-0.906307779', 'shell_width': '20.827733429', 'shell_depth': '12.870620507', 'ground_storey_height': '3.846323829', 'upper_storey_height': '3.200981297', 'storeys': '3', 'door_width': '2.828766680', 'door_height': '2.822215665', 'door_local_x': '0.000000000', 'door_local_z': '6.435310253', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=36
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
