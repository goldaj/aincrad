"""E09521 — Maison-atelier de maquettes de petits porches à pente latérale ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E09521', 'entrance_id': '109521', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+11', 'plan_x': '1329.470000000', 'plan_z': '3281.430000000', 'game_x': '4163.470214844', 'game_y': '0.020000000', 'game_z': '3063.429931641', 'angle_rad': '-2.746624651', 'sx': '0.706111096', 'sy': '1.016775608', 'sz': '0.862931027', 'threshold_x': '4165.170246582', 'threshold_z': '3059.351887512', 'outward_x': '0.384778655', 'outward_z': '-0.923008877', 'shell_width': '11.749688637', 'shell_depth': '8.836413712', 'ground_storey_height': '3.799690447', 'upper_storey_height': '3.162172141', 'storeys': '3', 'door_width': '1.595811077', 'door_height': '2.787998717', 'door_local_x': '0.000000000', 'door_local_z': '4.418206856', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=290
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
