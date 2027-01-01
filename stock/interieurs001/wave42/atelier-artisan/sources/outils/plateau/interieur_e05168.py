"""E05168 — Maison-atelier de montage de petits bancs à traverse haute ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E05168', 'entrance_id': '105168', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+09', 'plan_x': '-1837.060000000', 'plan_z': '2561.430000000', 'game_x': '996.940002441', 'game_y': '0.919999957', 'game_z': '2343.429931641', 'angle_rad': '-2.528458492', 'sx': '0.767222216', 'sy': '1.064053774', 'sz': '1.111206910', 'threshold_x': '1000.213862305', 'threshold_z': '2338.776881104', 'outward_x': '0.575433552', 'outward_z': '-0.817848536', 'shell_width': '12.766577679', 'shell_depth': '11.378758756', 'ground_storey_height': '3.976368953', 'upper_storey_height': '3.309207237', 'storeys': '3', 'door_width': '1.733922209', 'door_height': '2.917635448', 'door_local_x': '0.000000000', 'door_local_z': '5.689379378', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=49
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
