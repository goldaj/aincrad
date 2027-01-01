"""E05639 — Maison-atelier de tournage de supports de petits chandeliers à double pied ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E05639', 'entrance_id': '105639', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+09', 'plan_x': '-1202.030000000', 'plan_z': '2635.900000000', 'game_x': '1631.969970703', 'game_y': '0.819999993', 'game_z': '2417.899902344', 'angle_rad': '-3.118379775', 'sx': '1.330555557', 'sy': '1.049324870', 'sz': '0.830172437', 'threshold_x': '1632.068627787', 'threshold_z': '2413.650564575', 'outward_x': '0.023210794', 'outward_z': '-0.999730593', 'shell_width': '22.140444461', 'shell_depth': '8.500965755', 'ground_storey_height': '3.768125609', 'upper_storey_height': '3.263400346', 'storeys': '3', 'door_width': '3.007055558', 'door_height': '2.877248794', 'door_local_x': '0.000000000', 'door_local_z': '4.250482877', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=24
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
