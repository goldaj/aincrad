"""E06935 — Maison-atelier de couture des petits coussins bordés de deux pans ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E06935', 'entrance_id': '106935', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+10', 'plan_x': '-2416.120000000', 'plan_z': '2850.570000000', 'game_x': '417.880004883', 'game_y': '0.560000002', 'game_z': '2632.570068359', 'angle_rad': '-2.903878797', 'sx': '1.216111093', 'sy': '0.985129058', 'sz': '1.061206905', 'threshold_x': '419.159464493', 'threshold_z': '2627.289481812', 'outward_x': '0.235481389', 'outward_z': '-0.971878858', 'shell_width': '20.236088584', 'shell_depth': '10.866758704', 'ground_storey_height': '3.971055234', 'upper_storey_height': '3.063751372', 'storeys': '2', 'door_width': '2.748411070', 'door_height': '2.701223878', 'door_local_x': '0.000000000', 'door_local_z': '5.433379352', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=147
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
