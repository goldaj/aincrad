"""E07230 — Maison-atelier de bobines à fil rond et trois pastilles ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E07230', 'entrance_id': '107230', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+10', 'plan_x': '2399.250000000', 'plan_z': '2902.730000000', 'game_x': '5233.250000000', 'game_y': '0.491079986', 'game_z': '2684.729980469', 'angle_rad': '-2.868623147', 'sx': '1.257777725', 'sy': '1.070988536', 'sz': '1.164655228', 'threshold_x': '5234.857587433', 'threshold_z': '2678.987729492', 'outward_x': '0.269592180', 'outward_z': '-0.962974588', 'shell_width': '20.929421342', 'shell_depth': '11.926069534', 'ground_storey_height': '3.845919832', 'upper_storey_height': '3.330774347', 'storeys': '3', 'door_width': '2.842577658', 'door_height': '2.936650565', 'door_local_x': '0.000000000', 'door_local_z': '5.963034767', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=173
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
