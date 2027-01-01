"""E05546 — Maison-atelier de montage des petits écritoires à étagère ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E05546', 'entrance_id': '105546', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+09', 'plan_x': '-524.410000000', 'plan_z': '2619.930000000', 'game_x': '2309.590087891', 'game_y': '0.839999974', 'game_z': '2401.929931641', 'angle_rad': '0.585208889', 'sx': '1.378333376', 'sy': '1.072894931', 'sz': '1.148275840', 'threshold_x': '2306.342588806', 'threshold_z': '2406.830790405', 'outward_x': '-0.552373524', 'outward_z': '0.833596719', 'shell_width': '22.935467376', 'shell_depth': '11.758344600', 'ground_storey_height': '4.009408357', 'upper_storey_height': '3.336703235', 'storeys': '3', 'door_width': '3.115033430', 'door_height': '2.941877900', 'door_local_x': '0.000000000', 'door_local_z': '5.879172300', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=39
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
