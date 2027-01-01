"""E09688 — Maison-atelier de fabrication des petites maquettes de banc à balustrade ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E09688', 'entrance_id': '109688', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+12', 'plan_x': '-1146.340000000', 'plan_z': '3305.900000000', 'game_x': '1687.660034180', 'game_y': '-0.010000000', 'game_z': '3087.899902344', 'angle_rad': '-0.416261016', 'sx': '1.409999978', 'sy': '1.051485777', 'sz': '0.834482738', 'threshold_x': '1689.387613068', 'threshold_z': '3091.807608643', 'outward_x': '0.404343586', 'outward_z': '0.914607164', 'shell_width': '23.462399628', 'shell_depth': '8.545103237', 'ground_storey_height': '3.775885425', 'upper_storey_height': '3.270120766', 'storeys': '3', 'door_width': '3.186599950', 'door_height': '2.883174000', 'door_local_x': '0.000000000', 'door_local_z': '4.272551618', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=404
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
