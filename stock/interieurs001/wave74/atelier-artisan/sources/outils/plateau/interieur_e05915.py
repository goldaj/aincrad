"""E05915 — Maison-atelier de tasses à anse haute et boucle de bord ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E05915', 'entrance_id': '105915', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '566.210000000', 'plan_z': '2681.470000000', 'game_x': '3400.209960938', 'game_y': '0.769999981', 'game_z': '2463.469970703', 'angle_rad': '0.711570764', 'sx': '1.137777779', 'sy': '0.981539071', 'sz': '0.864655149', 'threshold_x': '3397.319000549', 'threshold_z': '2466.822727966', 'outward_x': '-0.653024174', 'outward_z': '0.757337064', 'shell_width': '18.932622248', 'shell_depth': '8.854068722', 'ground_storey_height': '3.524706803', 'upper_storey_height': '3.052586510', 'storeys': '3', 'door_width': '2.571377781', 'door_height': '2.691380132', 'door_local_x': '0.000000000', 'door_local_z': '4.427034361', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=172
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
