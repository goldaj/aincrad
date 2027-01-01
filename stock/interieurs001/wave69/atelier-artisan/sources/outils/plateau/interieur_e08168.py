"""E08168 — Maison-atelier de pains ovales à deux grains et entaille centrale ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E08168', 'entrance_id': '108168', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+11', 'plan_x': '-667.430000000', 'plan_z': '3073.230000000', 'game_x': '2166.570068359', 'game_y': '0.280000001', 'game_z': '2855.229980469', 'angle_rad': '0.350462122', 'sx': '1.282777722', 'sy': '1.045546770', 'sz': '0.996551734', 'threshold_x': '2164.818270721', 'threshold_z': '2860.022174988', 'outward_x': '-0.343331876', 'outward_z': '0.939214152', 'shell_width': '21.345421292', 'shell_depth': '10.204689760', 'ground_storey_height': '3.754558451', 'upper_storey_height': '3.251650455', 'storeys': '3', 'door_width': '2.899077651', 'door_height': '2.866889244', 'door_local_x': '0.000000000', 'door_local_z': '5.102344880', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=218
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
