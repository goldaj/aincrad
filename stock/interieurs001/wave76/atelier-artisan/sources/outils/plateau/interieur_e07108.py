"""E07108 — Maison-atelier de bobines à talon évasé et cordage incliné ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E07108', 'entrance_id': '107108', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '2020.200000000', 'plan_z': '2881.860000000', 'game_x': '4854.200195312', 'game_y': '0.519999981', 'game_z': '2663.860107422', 'angle_rad': '-2.824640845', 'sx': '1.369999959', 'sy': '0.970332146', 'sz': '1.199137921', 'threshold_x': '4856.113730164', 'threshold_z': '2658.026334839', 'outward_x': '0.311671653', 'outward_z': '-0.950189866', 'shell_width': '22.796799324', 'shell_depth': '12.279172314', 'ground_storey_height': '3.484462735', 'upper_storey_height': '3.017732973', 'storeys': '3', 'door_width': '3.096199908', 'door_height': '2.660650743', 'door_local_x': '0.000000000', 'door_local_z': '6.139586157', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=148
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
