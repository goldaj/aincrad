"""E06248 — Maison-atelier de montage des beurriers à cloche ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E06248', 'entrance_id': '106248', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+09', 'plan_x': '-679.530000000', 'plan_z': '2735.490000000', 'game_x': '2154.469970703', 'game_y': '0.699999988', 'game_z': '2517.489990234', 'angle_rad': '-2.693392095', 'sx': '1.417222270', 'sy': '1.079296112', 'sz': '1.003448279', 'threshold_x': '2156.696345367', 'threshold_z': '2512.859789734', 'outward_x': '0.433344529', 'outward_z': '-0.901228339', 'shell_width': '23.582578573', 'shell_depth': '10.275310374', 'ground_storey_height': '4.033329571', 'upper_storey_height': '3.356610909', 'storeys': '3', 'door_width': '3.202922330', 'door_height': '2.959429939', 'door_local_x': '0.000000000', 'door_local_z': '5.137655187', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=117
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
