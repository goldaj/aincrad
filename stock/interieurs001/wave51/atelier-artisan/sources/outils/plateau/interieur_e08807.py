"""E08807 — Maison-atelier de pochettes à double rivet central ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E08807', 'entrance_id': '108807', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+11', 'plan_x': '-2311.330000000', 'plan_z': '3177.550000000', 'game_x': '522.669982910', 'game_y': '0.149999991', 'game_z': '2959.550048828', 'angle_rad': '-2.831447650', 'sx': '1.003888916', 'sy': '1.161728859', 'sz': '1.229310295', 'threshold_x': '524.590912170', 'threshold_z': '2953.556274414', 'outward_x': '0.305196725', 'outward_z': '-0.952289325', 'shell_width': '16.704711567', 'shell_depth': '12.588137424', 'ground_storey_height': '4.171768332', 'upper_storey_height': '3.612976751', 'storeys': '3', 'door_width': '2.268788951', 'door_height': '3.185460531', 'door_local_x': '0.000000000', 'door_local_z': '6.294068712', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=319
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
