"""E07510 — Maison-atelier de porte-registres à deux jambes en V inversé ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E07510', 'entrance_id': '107510', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+10', 'plan_x': '1458.050000000', 'plan_z': '2950.670000000', 'game_x': '4292.049804688', 'game_y': '0.429999977', 'game_z': '2732.669921875', 'angle_rad': '-0.367566353', 'sx': '0.691111087', 'sy': '0.952968895', 'sz': '1.112930976', 'threshold_x': '4294.097429047', 'threshold_z': '2737.987514648', 'outward_x': '0.359345408', 'outward_z': '0.933204628', 'shell_width': '11.500088493', 'shell_depth': '11.396413194', 'ground_storey_height': '3.422111304', 'upper_storey_height': '2.963733265', 'storeys': '3', 'door_width': '1.561911057', 'door_height': '2.613040711', 'door_local_x': '0.000000000', 'door_local_z': '5.698206597', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=195
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
