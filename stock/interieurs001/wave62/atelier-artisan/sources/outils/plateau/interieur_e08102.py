"""E08102 — Maison-atelier de petits gâteaux à trois bandes de crème ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E08102', 'entrance_id': '108102', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+10_+11', 'plan_x': '-269.860000000', 'plan_z': '3061.460000000', 'game_x': '2564.139892578', 'game_y': '0.299999982', 'game_z': '2843.459960938', 'angle_rad': '0.321838713', 'sx': '1.281111101', 'sy': '1.080687881', 'sz': '0.980172411', 'threshold_x': '2562.552489319', 'threshold_z': '2848.220771790', 'outward_x': '-0.316311399', 'outward_z': '0.948655416', 'shell_width': '21.317688726', 'shell_depth': '10.036965493', 'ground_storey_height': '4.038530609', 'upper_storey_height': '3.360939308', 'storeys': '3', 'door_width': '2.895311089', 'door_height': '2.963246168', 'door_local_x': '0.000000000', 'door_local_z': '5.018482746', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=260
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
