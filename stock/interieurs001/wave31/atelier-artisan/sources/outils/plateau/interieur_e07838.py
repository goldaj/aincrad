"""E07838 — Maison-atelier de préparation des petites galettes à perles sucrées ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E07838', 'entrance_id': '107838', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+10', 'plan_x': '559.190000000', 'plan_z': '3012.230000000', 'game_x': '3393.189941406', 'game_y': '0.359999985', 'game_z': '2794.229980469', 'angle_rad': '2.966187057', 'sx': '1.031666654', 'sy': '1.016192675', 'sz': '1.133620651', 'threshold_x': '3392.177075729', 'threshold_z': '2788.514902344', 'outward_x': '-0.174507525', 'outward_z': '-0.984655840', 'shell_width': '17.166933130', 'shell_depth': '11.608275471', 'ground_storey_height': '3.797512025', 'upper_storey_height': '3.160359218', 'storeys': '3', 'door_width': '2.331566639', 'door_height': '2.786400314', 'door_local_x': '0.000000000', 'door_local_z': '5.804137736', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=287
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
