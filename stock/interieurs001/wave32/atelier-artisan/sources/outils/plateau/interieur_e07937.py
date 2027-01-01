"""E07937 — Maison-atelier de préparation des petites galettes à cercle de fruits ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E07937', 'entrance_id': '107937', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+10', 'plan_x': '2360.840000000', 'plan_z': '3030.670000000', 'game_x': '5194.839843750', 'game_y': '0.329999983', 'game_z': '2812.669921875', 'angle_rad': '-2.533170897', 'sx': '1.406666678', 'sy': '0.961045027', 'sz': '1.223275828', 'threshold_x': '5198.419704895', 'threshold_z': '2807.530668945', 'outward_x': '0.571573143', 'outward_z': '-0.820551121', 'shell_width': '23.406933525', 'shell_depth': '12.526344478', 'ground_storey_height': '3.451112691', 'upper_storey_height': '2.988850033', 'storeys': '3', 'door_width': '3.179066693', 'door_height': '2.635185463', 'door_local_x': '0.000000000', 'door_local_z': '6.263172239', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=289
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
