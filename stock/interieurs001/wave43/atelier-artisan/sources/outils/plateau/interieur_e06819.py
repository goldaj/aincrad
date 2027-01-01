"""E06819 — Maison-atelier de montage des carnets à boucle latérale ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E06819', 'entrance_id': '106819', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+10', 'plan_x': '1088.960000000', 'plan_z': '2829.400000000', 'game_x': '3922.959960938', 'game_y': '0.579999983', 'game_z': '2611.399902344', 'angle_rad': '2.975611834', 'sx': '1.293333275', 'sy': '1.039331675', 'sz': '1.024137887', 'threshold_x': '3922.093616943', 'threshold_z': '2606.228380127', 'outward_x': '-0.165219751', 'outward_z': '-0.986256779', 'shell_width': '21.521065700', 'shell_depth': '10.487171965', 'ground_storey_height': '4.189545980', 'upper_storey_height': '3.232321508', 'storeys': '2', 'door_width': '2.922933202', 'door_height': '2.849847452', 'door_local_x': '0.000000000', 'door_local_z': '5.243585982', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=161
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
