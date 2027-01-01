"""E05059 — Maison-atelier de montage de petites maquettes de banc à dossier courbe ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E05059', 'entrance_id': '105059', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+09', 'plan_x': '1299.370000000', 'plan_z': '2543.560000000', 'game_x': '4133.370117188', 'game_y': '0.937759995', 'game_z': '2325.560058594', 'angle_rad': '-0.166329877', 'sx': '0.695000016', 'sy': '1.089973927', 'sz': '1.240517217', 'threshold_x': '4134.421688385', 'threshold_z': '2331.823850708', 'outward_x': '0.165564000', 'outward_z': '0.986199048', 'shell_width': '11.564800263', 'shell_depth': '12.702896305', 'ground_storey_height': '4.073232563', 'upper_storey_height': '3.389818912', 'storeys': '3', 'door_width': '1.570700036', 'door_height': '2.988708507', 'door_local_x': '0.000000000', 'door_local_z': '6.351448153', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=15
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
