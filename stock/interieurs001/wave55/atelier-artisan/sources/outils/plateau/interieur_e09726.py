"""E09726 — Maison-atelier de petits porte-linges à pieds croisés ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E09726', 'entrance_id': '109726', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+21_+12', 'plan_x': '2645.210000000', 'plan_z': '3309.760000000', 'game_x': '5479.209960938', 'game_y': '-0.010000000', 'game_z': '3091.760009766', 'angle_rad': '-2.509085311', 'sx': '1.235555546', 'sy': '1.016779304', 'sz': '0.883620695', 'threshold_x': '5481.884490662', 'threshold_z': '3088.111076355', 'outward_x': '0.591168905', 'outward_z': '-0.806547782', 'shell_width': '20.559644292', 'shell_depth': '9.048275920', 'ground_storey_height': '3.893247953', 'upper_storey_height': '3.162183634', 'storeys': '2', 'door_width': '2.792355535', 'door_height': '2.788008850', 'door_local_x': '0.000000000', 'door_local_z': '4.524137960', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=323
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
