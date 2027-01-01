"""E09454 — Maison-atelier de montage des petits porte-linges à deux entretoises ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E09454', 'entrance_id': '109454', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+11', 'plan_x': '365.070000000', 'plan_z': '3272.830000000', 'game_x': '3199.070068359', 'game_y': '0.030679999', 'game_z': '3054.830078125', 'angle_rad': '-2.854311461', 'sx': '1.385555566', 'sy': '0.919668615', 'sz': '1.188793154', 'threshold_x': '3200.794687347', 'threshold_z': '3048.992900391', 'outward_x': '0.283345891', 'outward_z': '-0.959017782', 'shell_width': '23.055644619', 'shell_depth': '12.173241895', 'ground_storey_height': '3.302529996', 'upper_storey_height': '2.860169392', 'storeys': '3', 'door_width': '3.131355579', 'door_height': '2.521731342', 'door_local_x': '0.000000000', 'door_local_z': '6.086620947', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=342
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
