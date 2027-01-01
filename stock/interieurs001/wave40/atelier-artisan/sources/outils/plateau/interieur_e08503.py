"""E08503 — Maison-atelier de montage des petites sacoches à fermoir oblong ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E08503', 'entrance_id': '108503', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+11', 'plan_x': '-630.490000000', 'plan_z': '3131.650000000', 'game_x': '2203.510009766', 'game_y': '0.209999993', 'game_z': '2913.649902344', 'angle_rad': '0.319046192', 'sx': '1.216666651', 'sy': '0.965386927', 'sz': '1.190517276', 'threshold_x': '2201.598105164', 'threshold_z': '2919.437744141', 'outward_x': '-0.313661029', 'outward_z': '0.949535022', 'shell_width': '20.245333080', 'shell_depth': '12.190896911', 'ground_storey_height': '3.891474703', 'upper_storey_height': '3.002353343', 'storeys': '2', 'door_width': '2.749666632', 'door_height': '2.647090954', 'door_local_x': '0.000000000', 'door_local_z': '6.095448455', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=295
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
