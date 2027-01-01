"""E06326 — Maison-atelier des potiers de bols à fond épais ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E06326', 'entrance_id': '106326', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+09', 'plan_x': '-1446.210000000', 'plan_z': '2747.750000000', 'game_x': '1387.790039062', 'game_y': '0.680000007', 'game_z': '2529.750000000', 'angle_rad': '0.308574203', 'sx': '1.348333384', 'sy': '1.017577410', 'sz': '0.857758626', 'threshold_x': '1386.456270294', 'threshold_z': '2533.934292297', 'outward_x': '-0.303700492', 'outward_z': '0.952767553', 'shell_width': '22.436267504', 'shell_depth': '8.783448334', 'ground_storey_height': '4.101854539', 'upper_storey_height': '3.164665744', 'storeys': '2', 'door_width': '3.047233447', 'door_height': '2.790197258', 'door_local_x': '0.000000000', 'door_local_z': '4.391724167', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=87
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
