"""E05840 — Maison-atelier de décoration des petits pots à bande basse ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E05840', 'entrance_id': '105840', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+09', 'plan_x': '-660.460000000', 'plan_z': '2669.250000000', 'game_x': '2173.540039062', 'game_y': '0.779999971', 'game_z': '2451.250000000', 'angle_rad': '-2.754653160', 'sx': '0.691666683', 'sy': '0.957921207', 'sz': '1.168965554', 'threshold_x': '2175.798553467', 'threshold_z': '2445.707385254', 'outward_x': '0.377355949', 'outward_z': '-0.926068296', 'shell_width': '11.509333606', 'shell_depth': '11.970207273', 'ground_storey_height': '3.667880301', 'upper_storey_height': '2.979134954', 'storeys': '2', 'door_width': '1.563166704', 'door_height': '2.626619949', 'door_local_x': '0.000000000', 'door_local_z': '5.985103636', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=108
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
