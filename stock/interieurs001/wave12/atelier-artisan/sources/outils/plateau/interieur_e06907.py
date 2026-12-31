"""E06907 — Atelier des carnets maintenus par élastiques ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E06907', 'entrance_id': '106907', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+10', 'plan_x': '-2277.520000000', 'plan_z': '2846.510000000', 'game_x': '556.479980469', 'game_y': '0.560000002', 'game_z': '2628.510009766', 'angle_rad': '-0.025132741', 'sx': '1.202222221', 'sy': '1.019475222', 'sz': '1.242241378', 'threshold_x': '556.639814806', 'threshold_z': '2634.868276978', 'outward_x': '0.025130095', 'outward_z': '0.999684189', 'shell_width': '20.004977759', 'shell_depth': '12.720551710', 'ground_storey_height': '4.109504618', 'upper_storey_height': '3.170567939', 'storeys': '2', 'door_width': '2.717022220', 'door_height': '2.795401058', 'door_local_x': '0.000000000', 'door_local_z': '6.360275855', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=163
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
