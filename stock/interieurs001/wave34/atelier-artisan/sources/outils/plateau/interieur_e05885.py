"""E05885 — Maison-atelier de montage des petites lanternes à cage carrée ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E05885', 'entrance_id': '105885', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+09', 'plan_x': '-333.140000000', 'plan_z': '2676.760000000', 'game_x': '2500.860107422', 'game_y': '0.769999981', 'game_z': '2458.760009766', 'angle_rad': '0.655545674', 'sx': '1.049444455', 'sy': '0.949848235', 'sz': '0.857758608', 'threshold_x': '2498.182947998', 'threshold_z': '2462.241397095', 'outward_x': '-0.609591898', 'outward_z': '0.792715408', 'shell_width': '17.462755734', 'shell_depth': '8.783448142', 'ground_storey_height': '3.636968890', 'upper_storey_height': '2.954028010', 'storeys': '2', 'door_width': '2.371744469', 'door_height': '2.604483859', 'door_local_x': '0.000000000', 'door_local_z': '4.391724071', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=120
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
