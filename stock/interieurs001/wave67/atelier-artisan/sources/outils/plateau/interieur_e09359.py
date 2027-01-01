"""E09359 — Maison-atelier de broches à quatre pétales et cœur rond ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E09359', 'entrance_id': '109359', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+11', 'plan_x': '1184.760000000', 'plan_z': '3259.820000000', 'game_x': '4018.760009766', 'game_y': '0.049999997', 'game_z': '3041.820068359', 'angle_rad': '-2.831098574', 'sx': '0.796111088', 'sy': '0.927898228', 'sz': '1.108620679', 'threshold_x': '4020.494235229', 'threshold_z': '3036.415347900', 'outward_x': '0.305529128', 'outward_z': '-0.952182730', 'shell_width': '13.247288505', 'shell_depth': '11.352275754', 'ground_storey_height': '3.467555679', 'upper_storey_height': '2.885763490', 'storeys': '3', 'door_width': '1.799211059', 'door_height': '2.544296942', 'door_local_x': '0.000000000', 'door_local_z': '5.676137877', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=311
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
