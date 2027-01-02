"""E08164 — Maison-atelier de bobines à fil en trois bagues disjointes ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E08164', 'entrance_id': '108164', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1739.590000000', 'plan_z': '3072.370000000', 'game_x': '1094.410034180', 'game_y': '0.282519996', 'game_z': '2854.370117188', 'angle_rad': '0.623082521', 'sx': '1.287777810', 'sy': '0.960699379', 'sz': '1.254310323', 'threshold_x': '1090.662492371', 'threshold_z': '2859.585373535', 'outward_x': '-0.583541194', 'outward_z': '0.812083540', 'shell_width': '21.428622756', 'shell_depth': '12.844137711', 'ground_storey_height': '3.449871472', 'upper_storey_height': '2.987775070', 'storeys': '3', 'door_width': '2.910377850', 'door_height': '2.634237698', 'door_local_x': '0.000000000', 'door_local_z': '6.422068855', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=137
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
