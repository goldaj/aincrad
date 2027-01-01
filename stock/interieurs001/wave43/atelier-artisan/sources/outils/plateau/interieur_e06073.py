"""E06073 — Maison-atelier de peinture de petites coupelles à trois motifs ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E06073', 'entrance_id': '106073', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '669.310000000', 'plan_z': '2706.670000000', 'game_x': '3503.310058594', 'game_y': '0.729999959', 'game_z': '2488.669921875', 'angle_rad': '-2.498089752', 'sx': '1.422777748', 'sy': '0.994217336', 'sz': '0.931896544', 'threshold_x': '3506.172851562', 'threshold_z': '2484.852878723', 'outward_x': '0.600001434', 'outward_z': '-0.799998924', 'shell_width': '23.675021729', 'shell_depth': '9.542620605', 'ground_storey_height': '4.007690082', 'upper_storey_height': '3.092015916', 'storeys': '2', 'door_width': '3.215477711', 'door_height': '2.726143936', 'door_local_x': '0.000000000', 'door_local_z': '4.771310303', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=147
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
