"""E05199 — Maison-atelier de montage des petits berceaux de vaisselle ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E05199', 'entrance_id': '105199', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+09', 'plan_x': '1161.010000000', 'plan_z': '2565.170000000', 'game_x': '3995.010009766', 'game_y': '0.911319971', 'game_z': '2347.169921875', 'angle_rad': '2.992890607', 'sx': '1.416666724', 'sy': '1.006366372', 'sz': '1.099137976', 'threshold_x': '3994.176256790', 'threshold_z': '2341.604440308', 'outward_x': '-0.148154628', 'outward_z': '-0.988964209', 'shell_width': '23.573334295', 'shell_depth': '11.255172873', 'ground_storey_height': '3.613861642', 'upper_storey_height': '3.129799417', 'storeys': '3', 'door_width': '3.201666797', 'door_height': '2.759456592', 'door_local_x': '0.000000000', 'door_local_z': '5.627586437', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=80
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
