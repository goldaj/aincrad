"""E06785 — Maison-atelier de couture des pochettes à double rabat courbe ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E06785', 'entrance_id': '106785', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+10', 'plan_x': '-1981.780000000', 'plan_z': '2824.970000000', 'game_x': '852.219970703', 'game_y': '0.589999974', 'game_z': '2606.969970703', 'angle_rad': '-0.231430673', 'sx': '1.242222175', 'sy': '1.067936659', 'sz': '0.865517262', 'threshold_x': '853.236413193', 'threshold_z': '2611.283273315', 'outward_x': '0.229370288', 'outward_z': '0.973339237', 'shell_width': '20.670576990', 'shell_depth': '8.862896763', 'ground_storey_height': '4.089129467', 'upper_storey_height': '3.321283009', 'storeys': '2', 'door_width': '2.807422115', 'door_height': '2.928282319', 'door_local_x': '0.000000000', 'door_local_z': '4.431448382', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=191
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
