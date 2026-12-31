"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0197'
SCENE='L0197'
ROW={'origin': 'L0197', 'entrance_id': '300197', 'model': 'Logette0', 'sx': '1.368631318', 'sy': '0.983500004', 'sz': '1.228123967', 'shell_width': '12.766592934', 'shell_depth': '7.742093491', 'ground_storey_height': '3.982191515', 'upper_storey_height': '3.256368513', 'storeys': '3', 'door_width': '2.526493413', 'door_height': '2.829529511', 'door_local_x': '0.000000000', 'threshold_x': '3458.128094333', 'threshold_z': '4207.587372538', 'outward_x': '0.234972238', 'outward_z': '0.972002082'}
PROFILE=['Atelier des étuis de cartes', 'Étuis de cartes', 'artisan des étuis souples de voyage', 'etuis_cartes', 'etuis', 'coffres', 'carte', '586a42', '89b068', '6a829c', 'c5e3b6', '755763', 'atelier']
INDEX=4
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
