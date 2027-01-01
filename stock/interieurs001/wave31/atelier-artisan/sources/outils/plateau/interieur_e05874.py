"""E05874 — Maison-atelier de montage des petits dessous de coupe à anneaux ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E05874', 'entrance_id': '105874', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+09', 'plan_x': '1972.780000000', 'plan_z': '2675.740000000', 'game_x': '4806.779785156', 'game_y': '0.769999981', 'game_z': '2457.739990234', 'angle_rad': '0.203156334', 'sx': '0.796111103', 'sy': '1.008823395', 'sz': '0.919827567', 'threshold_x': '4805.829584732', 'threshold_z': '2462.352654419', 'outward_x': '-0.201761754', 'outward_z': '0.979434630', 'shell_width': '13.247288756', 'shell_depth': '9.419034287', 'ground_storey_height': '3.622684811', 'upper_storey_height': '3.137440758', 'storeys': '3', 'door_width': '1.799211093', 'door_height': '2.766193748', 'door_local_x': '0.000000000', 'door_local_z': '4.709517144', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=98
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
