"""E05709 — Atelier des coupes à pied de métal ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E05709', 'entrance_id': '105709', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+09', 'plan_x': '2191.490000000', 'plan_z': '2647.580000000', 'game_x': '5025.490234375', 'game_y': '0.810000002', 'game_z': '2429.580078125', 'angle_rad': '-2.884505644', 'sx': '1.127222187', 'sy': '1.005383253', 'sz': '1.002586205', 'threshold_x': '5026.795434723', 'threshold_z': '2424.615541992', 'outward_x': '0.254264381', 'outward_z': '-0.967134750', 'shell_width': '18.756977188', 'shell_depth': '10.266482740', 'ground_storey_height': '3.849612476', 'upper_storey_height': '3.126741917', 'storeys': '2', 'door_width': '2.547522142', 'door_height': '2.756760880', 'door_local_x': '0.000000000', 'door_local_z': '5.133241370', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=138
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
