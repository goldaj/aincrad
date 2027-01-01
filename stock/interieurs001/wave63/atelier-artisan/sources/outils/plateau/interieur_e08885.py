"""E08885 — Maison-atelier de maquettes de pavillons à deux arches frontales ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E08885', 'entrance_id': '108885', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+11', 'plan_x': '1985.810000000', 'plan_z': '3190.830000000', 'game_x': '4819.810058594', 'game_y': '0.138679996', 'game_z': '2972.830078125', 'angle_rad': '0.402821998', 'sx': '0.745000015', 'sy': '1.094916224', 'sz': '0.887068987', 'threshold_x': '4818.029602966', 'threshold_z': '2977.008338928', 'outward_x': '-0.392016020', 'outward_z': '0.919958390', 'shell_width': '12.396800253', 'shell_depth': '9.083586424', 'ground_storey_height': '4.091701931', 'upper_storey_height': '3.405189458', 'storeys': '3', 'door_width': '1.683700034', 'door_height': '3.002260288', 'door_local_x': '0.000000000', 'door_local_z': '4.541793212', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=333
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
