import io
import os
from datetime import datetime
from flask import Flask, render_template_string, request, send_file
# Requerido: pip install fpdf2
from fpdf import FPDF

app = Flask(__name__, static_folder=os.path.join(os.path.dirname(os.path.abspath(__file__)), "static"), static_url_path="/static")

# 🔮 PREDICCIONS DE L'ORACLE DEL DIA (Injectades dinàmicament des de Python)
PREDICCIONES = [
    "Avui Zeus està de bon humor: esquivaràs els seus raigs, però vés amb compte amb les cagarades de Pegàs.",
    "Hades et vigila de prop. Si avui se't crema el menjar, ja saps de qui és la culpa.",
    "En Fil pensa que estàs baix de forma... Fes 20 flexions abans que et llanci un ganivet!",
    "La Mègara t'aconsella que avui no et fiïs dels desconeguts que porten sandàlies brillants.",
    "Pena i Panic han sabotejat els teus plans d'avui. Revisa bé la sola de les teves sabates.",
    "Avui brillaràs més que les Muses cantant Gòspel. Vine a per totes, heroi!",
    "L'Oracle avisa: Un centaure bloquejarà el teu camí avui, usa la teva força o el teu enginy."
]

@app.route("/")
def pagina_hercules():
    # Calcular predicció diària basant-se en el dia de l'any (1-365)
    dia_del_ano = datetime.now().timetuple().tm_yday
    prediccion_hoy = PREDICCIONES[dia_del_ano % len(PREDICCIONES)]

    html_content = """
<!DOCTYPE html>
<html lang="ca">
<head>
<meta charset="UTF-8">
<title>Hèrcules: Mite vs Disney</title>
<script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.6.0/dist/confetti.browser.min.js"></script>
<style>
    /* CURSOR PERSONALITZAT I TRANSICIÓ */
    html, body { cursor: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='24' height='24' style='font-size:18px'><text y='18'>⚡</text></svg>"), auto; }
    button, .char-card, .punto { cursor: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='24' height='24' style='font-size:18px'><text y='18'>👆</text></svg>"), pointer !important; }
    
    body{font-family:Segoe UI,sans-serif; transition: 0.8s ease-in-out; margin:0; padding:20px; position: relative;}
    
    /* EFECTE TRANSICIÓ DE FONS (OLIMP VS INFRAMÓN) */
    .mortals{background: linear-gradient(135deg, #fffbeb 0%, #f0f9ff 100%); color:#1e293b}
    .dioses{background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%); color:#facc15}
    
    /* MODE HEROI SUPREM (METAMORFOSI 5/5) */
    .heroe-supremo { background: linear-gradient(135deg, #fef08a 0%, #eab308 100%) !important; color: #1e293b !important; }
    .heroe-supremo .header { background: linear-gradient(90deg, #ca8a04, #eab308) !important; color: white !important; box-shadow: 0 4px 25px rgba(234,179,8,0.7) !important;}
    
    .container{max-width:1200px; margin:auto; position: relative; z-index: 10;}
    .header{text-align:center; padding:30px; border-radius:15px; margin-bottom:20px; transition: 0.5s;}
    .mortals .header{background: linear-gradient(90deg, #0284c7, #0369a1); color:white; box-shadow: 0 4px 15px rgba(2,132,199,0.3);}
    .dioses .header{background: linear-gradient(90deg, #311042, #4a0e0e); color:#facc15; box-shadow: 0 4px 15px rgba(0,0,0,0.5);}
    
    /* ORACLE DEL DIA */
    .oraculo-box { background: rgba(255, 255, 255, 0.15); border: 2px solid #eab308; padding: 15px; border-radius: 10px; margin-bottom: 20px; text-align: center; font-weight: bold; font-style: italic; backdrop-filter: blur(5px); }
    .mortals .oraculo-box { color: #0369a1; background: #f0fdf4; border-color: #0284c7; }
    
    .table-container{background:white; padding:20px; border-radius:12px; overflow-x:auto; box-shadow:0 4px 6px rgba(0,0,0,.1); margin-bottom:30px; color:black}
    table{width:100%; border-collapse:collapse}
    th,td{padding:12px; border:1px solid #ddd; vertical-align:top}
    th{background:#0284c7; color:white}
    
    .gallery{display:grid; grid-template-columns:repeat(auto-fill,minmax(220px,1fr)); gap:20px}
    .char-card{background:white; border-radius:12px; overflow:hidden; box-shadow:0 4px 6px rgba(0,0,0,.1); cursor:pointer; color:black}
    .char-card img{width:100%; height:180px; object-fit:cover}
    .char-info{text-align:center; padding:10px}
    
    .modal{display:none; position:fixed; left:0; top:0; width:100%; height:100%; background:rgba(0,0,0,.8); justify-content:center; align-items:center; z-index:1000}
    .modal-content{background:white; padding:25px; border-radius:12px; max-width:700px; width:90%; position:relative; color:black}
    .close{position:absolute; right:15px; top:10px; font-size:24px; cursor:pointer}
    button{padding:10px 15px; cursor:pointer; border-radius:5px; border:none; font-weight:bold; margin:5px; transition: 0.2s;}
    button:hover { transform: scale(1.05); }

    /* ESTILOS DEL MAPA */
    #mapa-container { position: relative; width: 100%; max-width: 900px; aspect-ratio: 613 / 506; margin: 40px auto; }
    .punto { position: absolute; width: 22px; height: 22px; background: #eab308; border-radius: 50%; cursor: pointer; border: 3px solid white; z-index: 10; transform: translate(-50%, -50%); transition: 0.3s; box-shadow: 0 0 8px rgba(0,0,0,0.4); }
    .punto:hover { transform: translate(-50%, -50%) scale(1.5); background: #dc2626; box-shadow: 0 0 12px #dc2626; }

    /* SECCIÓ QUIZ JUNTAMENT AMB LEADERBOARD */
    .quiz-section { display: grid; grid-template-columns: 2fr 1fr; gap: 20px; margin-top: 30px; }
    @media (max-width: 768px) { .quiz-section { grid-template-columns: 1fr; } }
    
    /* BARRA DE PROGRÉS DEL QUIZ */
    .progress-container { width: 100%; background-color: #e2e8f0; border-radius: 10px; margin: 15px 0; overflow: hidden; }
    .progress-bar { width: 0%; height: 15px; background: linear-gradient(90deg, #facc15, #eab308); transition: width 0.4s ease; }
    
    /* LEADERBOARD FICTICI */
    .leaderboard { background: #1e293b; color: white; padding: 20px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
    .leaderboard h3 { color: #facc15; margin-top: 0; text-align: center; }
    .leaderboard-row { display: flex; justify-content: space-between; padding: 8px 0; border-bottom: 1px solid #334155; }
    .leaderboard-row.user-row { color: #60a5fa; font-weight: bold; }

    /* BOTÓ DEL PÀNIC DE HADES */
    .panic-button { position: fixed; bottom: 20px; right: 20px; width: 60px; height: 60px; background: #dc2626; color: white; border-radius: 50%; font-size: 30px; display: flex; justify-content: center; align-items: center; box-shadow: 0 4px 10px rgba(0,0,0,0.3); z-index: 999; animation: pulse 2s infinite; border: 2px solid white; }
    @keyframes pulse { 0% { transform: scale(1); } 50% { transform: scale(1.1); box-shadow: 0 4px 20px rgba(220,38,38,0.6); } 100% { transform: scale(1); } }
    
    /* ANIMACIÓ TREMOLOR PANTALLA */
    .tremor-effect { animation: tremor 0.1s infinite; }
    @keyframes tremor { 0% { transform: translate(3px, 2px) rotate(0deg); } 10% { transform: translate(-2px, -3px) rotate(-1deg); } 20% { transform: translate(-4px, 0px) rotate(1.5deg); } 30% { transform: translate(0px, 3px) rotate(0deg); } 40% { transform: translate(2px, -2px) rotate(1deg); } 50% { transform: translate(-2px, 3px) rotate(-1.5deg); } 60% { transform: translate(-4px, 2px) rotate(0deg); } 70% { transform: translate(3px, 2px) rotate(-1deg); } 80% { transform: translate(-2px, -2px) rotate(1deg); } 90% { transform: translate(3px, 3px) rotate(0deg); } 100% { transform: translate(2px, -3px) rotate(-1deg); } }

    /* 📸 EFECTE PAPARAZZI MILLORAT VISUALMENT */
    .flash-overlay {
        position: fixed;
        top: 0; left: 0; width: 100vw; height: 100vh;
        background: white;
        z-index: 99999;
        pointer-events: none;
        display: none;
    }
    .flash-effect {
        display: block !important;
        animation: paparazziFlashes 1.5s steps(2, start) infinite;
    }
    @keyframes paparazziFlashes {
        0%, 100% { background-color: rgba(255, 255, 255, 0.95); filter: brightness(2); }
        50% { background-color: transparent; }
    }

    /* CANVAS DE FOC BLAU */
    #fireCanvas { position: fixed; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; z-index: 1; display: none; }
</style>
</head>
<body class="mortals">
<div style="text-align: center; padding: 15px; background: rgba(255,255,255,0.8); border-bottom: 2px solid #ca8a04; position: relative; z-index: 9999;">
    <button onclick="mostrarHistoria('disney')" style="background-color: #0063e5; color: white; padding: 10px 20px; border-radius: 20px; font-weight: bold; margin-right: 10px;">Disney</button>
    <button onclick="mostrarHistoria('mito')" style="background-color: #dc2626; color: white; padding: 10px 20px; border-radius: 20px; font-weight: bold;">Mite</button>
</div>

<script>
function mostrarHistoria(tipo) {
    let titulo = "";
    let texto = "";

    if (tipo === 'disney') {
        titulo = "La història segons Disney";
        texto = "Al Mont Olimp, el naixement d'Hèrcules, fill legítim dels reis divins Zeus i Hera, és celebrat per tots els déus. No obstant això, el seu oncle Hades, el malvat senyor de l'Inframón, planeja un cop d'estat per destronar Zeus i governar el cosmos. Les Moires adverteixen Hades que el nadó és l'únic capaç de frustrar os seus plans quan els Titans siguin alliberats, per la qual cosa envia els seus sequaços, Pena i Panic, a secuestrar-lo. Els monstres li subministren una poció màgica per despullar-lo de la seva divinitat i poder assassinar-lo; tanmateix, en deixar-se l'última gota del flascó, el petit esdevé mortal però conserva una força sobrehumana. Trobat i criat per uns bondadosos camperols, Hèrcules creix com un jove maldestre i rebutjat per la societat a causa del seu poder incontrolable.<br><br>Després de descobrir la veritat sobre el seu passat en un temple de Zeus, el seu pare celestial li revela que l'única manera de tornar a la llar dels déus és démontrant que és un «heroi vertader» a la Terra. Per aconseguir-ho, el jove entrena durament sota la tutela de Filoctetes, un sàtir rondinaire que el converteix en un gran guerrer. Junts viatgen a la caòtica ciutat de Tebes, on Hèrcules es transforma en una celebritat de masses en derrotar l'Hidra i altres monstres enviats en secret per Hades. Malgrat la seva immensa fama i riquesa, Zeus li adverteix que el reconeixement popular no basta per aconseguir la immortalitat. La situació es complica quan s'enamora de Mègara, una dona captiva d'un contracte amb Hades, qui aprofita aquest punt feble per arrabassar-li la força a canvi de protegir la jove.<br><br>Amb un Hèrcules indefens, el déu dels morts allibera els Titans i envaeix l'Olimp amb èxit. Tot i així, Mègara es sacrifica per salvar l'heroi d'un aixafament imminent, un acto que trenca el pacte d'Hades i li retorna la seva força descomunal. L'heroi vola ràpidament a l'Olimp, derrota els Titans i salva la família divina. Finalment, per rescatar l'ànima de la seva estimada, Hèrcules descendeix a l'Inframón i slippery ofereix la seva pròpia vida a canvi de la d'ella; aquest sacrifici definitiu basat en l'amor pur activa la seva naturalesa divina, convertint-lo de nou en un déu immortal. Tot i haver guanyat el dret de viure a l'Olimp, Hèrcules decideix renunciar a la immortalitat per quedar-se a la Terra com un mortal al safe del costat de Mègara.";
    } else if (tipo === 'mito') {
        titulo = "La història segons el Mite";
        texto = "Heracles (Hèrcules en la tradició romana) és el fill fruit d'una infidelitat de Zeus amb la reina mortal Alcmena. Hera, l'esposa legítima de Zeus i reina de l'Olimp, consumida per la gelosia, jura destruir el nen des de la seva cuna, enviant-li dues serps gegants que el nadó estrangula fàcilment gràcies a la seva força divina. A diferència del film animat, Hera és la seva enemiga més implacable, mentre que Hades no té cap rivalitat amb ell. Heracles creix, es converteix en un guerrer llegendari i es casa amb la princesa Mègara, amb qui té diversos fills. No obstant això, Hera li provoca un atac de bogeria temporal tan sever que l'heroi confon la seva pròpia família amb monstres i els assassina a tots. En recuperar la cordura i veure la massacre, la culpa el submergeix en una profunda foscor.<br><br>Per purificar el seu terrible crim, l'heroi viatja a l'Oracle de Delfos. La pitonissa el condueix a posar-se sota les ordres del seu covard cosí, el rei Euristeu de Micenes, qui, aterroritzat pel poder d'Heracles, li imposa els cèlebres Dotze Treballs. Aquestes tasques sobrehumanes inclouen escorxar el Lleó de Nemea, decapitar l'Hidra de Lerna i, finalment, descendir a les profunditats de l'Inframón sense cap arma per capturar el gos de tres caps, Cèrber. Durant dotze anys de sofriment, l'heroi supera cada repte combinant la seva força bruta amb el seu enginy, guanyant-se el respecte i la por de tot el món antic. Un cop lliure del seu càstig, intenta reconstruir la seva vida i es casa de nou, aquest cop amb la jove Deianira.<br><br>La tragèdia final llega quan el centaure Nessos intenta sobrepassar-se amb Deianira. Heracles el fereix de mort amb una fletxa enverinada amb la sang de l'Hidra. Abans de morir, el centaure enganya la dona dient-li que la seva sang actua com un filtre d'amor infal·lible. Anys després, tement perdre l'amor d'Heracles, Deianira impregna una túnica amb aquesta sang i li regala. En posar-se-la, el verí de l'Hidra crema la carn de l'heroi causant-li un dolor insuportable. Incapaç de morir a causa de la seva part divina, Heracles construeix la seva pròpia pira funerària a la muntanya i s'hi crema viu per posar fi al seu suplici. Al morir el seu cos mortal, Zeus intervé des dels cels i absorveix la seva essència pura: Heracles ascendeix triomfant al Mont Olimp, es reconcilia finalment amb Hera i aconsegueix la immortalitat eterna com un déu vertader.";
    }

    document.getElementById('mTitle').innerText = titulo;
    document.getElementById('mText').innerHTML = '<p style="line-height: 1.6; text-align: justify; color: black;">' + texto + '</p>';
    document.getElementById('modal').style.display = 'flex';
}
</script>
<canvas id="fireCanvas"></canvas>

<div id="paparazzi-layer" class="flash-overlay"></div>

<div class="container">
<div class="oraculo-box">
    🔮 <strong>L'Oracle de Delfos diu avui:</strong> {{ prediccion }}
</div>

<div class="header">
    <h1>🏛️ HÈRCULES: EL MITE VS DISNEY</h1>
    <button onclick="toggleMode()">Alternar Mode (Olimp / Inframón)</button>
    <button onclick="reproducirAudio()">🎵 Ambient</button>
    <button onclick="discover()">Quin personatge ets?</button>
    <h2 id="resultado"></h2>
</div>

<div class="table-container">
<table>
<thead><tr><th>Aspecte</th><th>Mitologia Grega</th><th>Pel·lícula Disney</th></tr></thead>
<tbody>
    <tr><td>Origen</td><td>Fill bastard de Zeus i Alcmena.</td><td>Fill legítim de Zeus i Hera.</td></tr>
    <tr><td>Nom</td><td>Hèracles.</td><td>Hèrcules.</td></tr>
    <tr><td>Hera</td><td>La seva principal enemiga.</td><td>Mare afectuosa i protectora.</td></tr>
    <tr><td>L'Enemic</td><td>Hera.</td><td>Hades.</td></tr>
    <tr><td>Motiu</td><td>Expiar els seus crims.</td><td>Convertir-se en un heroi vertader.</td></tr>
    <tr><td>Mègara</td><td>Víctima tràgica.</td><td>Heroïna independent.</td></tr>
    <tr><td>Pegàs</td><td>No relacionat amb Hèracles.</td><td>Millor amic d'Hèrcules.</td></tr>
    <tr><td>Final</td><td>Mor i ascendeix a l'Olimp.</td><td>Es queda amb Meg a la Terra.</td></tr>
</tbody>
</table>
</div>

<div style="margin: 40px auto;">
<h2 style="color: #d4af37; margin-bottom: 10px; text-align: center;">🗺️ Mapa de les 12 Tasques d'Hèracles</h2>
<div id="mapa-container">
    <img src="/static/mapa_grecia.jpg" style="width: 100%; height: auto; border-radius: 15px; border: 5px solid #d4af37; display: block;">
    
    <div class="punto" data-t="1. El lleó de Nemea" data-d="El lleó era una bèstia ferotge amb una pell impenetrable que cap arma podia travessar. Hèracles, en veure que les fletxes rebotaven, va utilitzar la seva força bruta per bloquear l'entrada de la cova. Va lluitar cos a cos contra la criatura hasta que va aconseguir escanyar-la com les seves pròpies hands. Va aprofitar les urpes de l'animal per escorxar-lo, creant una pell que va usar com a armadura personal." data-p="Es representa molt breument durant el muntatge de la cançó 'Zero to Hero'. Hèracles derrota el lleó com facilitat en un coliseu, demostrant la seva fama creixent, encara que s'omet el detalle del combat a la cova i l'obtenció de la pell protectora." style="top: 48.88%; left: 36.09%;"></div>
    <div class="punto" data-t="2. L'Hidra de Lerna" data-d="Aquest monstre aquàtic tenia múltiples caps i el seu alè era extremadament verinós per a qualsewon mortal. El repte principal era que, per cada cap que Hèracles tallava, en sorgien dos més amb el doble de ferocitat. Juntament com el seu nebot Iolau, va desenvolupar la tàctica de cauteritzar els colls después de cada decapitació per evitar la regeneració. Finalment, va aconseguir enterrar sota una pesada roca el cap central, l'única que era immortal." data-p="És un dels pocs treballs que apareix visualment. Hèracles s'enfronta a l'Hidra a la pel·lícula, pero es mostra com un enemic ràpid de vèncer en comparació amb el repte monumental del mito, servint només per augmentar la seva popularitat com a celebritat." style="top: 55.59%; left: 37.34%;"></div>
    <div class="punto" data-t="3. La cérvola de Cerinea" data-d="Aquesta criatura era una cérvola veloç amb peülles de bronze i banyes d'or, consagrada a la deessa Àrtemis. Ferir-la o matar-la hauria estat un sacrilegi imperdonable que hauria atret la ira dels déus contra l'heroi. Hèracles va demostrar una paciència sobrehumana, perseguint l'animal a través de toda Grècia durant un año sencer sans parar. Finalment, va aconseguir capturar-la amb una trampa enginyosa, evitant vessar una sola gota de sang durant el procés." data-p="L'episodi de la cérvola, que destaca la paciència i el respecte diví, no té lloc en la pel·lícula. El film ignora aquest aspecte de la llegenda per centrar-se en accions directes i combatives." style="top: 45.94%; left: 32.11%;"></div>
    <div class="punto" data-t="4. El senglar d'Erimant" data-d="Una bèstia gegant i devastadora baixava de les muntanyes d'Arcàdia per destruir els cultius dels agricultors. Hèracles va perseguir el senglar hasta les zones d'alta muntanya on la nev s'acumulava profundament. L'animal, en intentar moure's per la neu, va quedar atrapat i va perdre la seva agilitat natural per defensar-se. Hèracles el va immobilitzar fàcilment amb cadenes i el va transportar viu fins al palau del rei Euristeu." data-p="Aquesta fita física no s'inclou a la cinta. La pel·lícula simplifica els dotze treballs en un muntatge musical ràpid os Hèracles derrota diversos monstres genèrics, pero el senglar no té cap aparició ni referència específica." style="top: 52.41%; left: 28.97%;"></div>
    <div class="punto" data-t="5. Els estables d'Augies" data-d="Le rei Augies posseïa un bestiar immens i no havia netejat els seus estables en més de trenta anys. La tasca consistia a netejar tota aquella brutícia acumulada en un sol dia, una cosa físicament impossible per a un home. Hèracles va recórrer a l'enginy en lloc de la força, desviant el curs dels rius Alfeu i Peneu. L'aigua va fluir com força a través dels estables, arrossegant tota la brutícia i deixant el lloc impecable en poques hores." data-p="Aquesta tasca d'enginy i intel·ligència és totalment ignorada a la pel·lícula. Disney prefereix mostrar Hèracles guanyant batalles contra criatures mitològiques en lloc de realitzar treballs de manteniment o gestió." style="top: 55.95%; left: 28.24%;"></div>
    <div class="punto" data-t="6. Les aus de l'Estímfal" data-d="Aquestes aus carnívores tenien plomes de bronze que disparaven com si fossin fletxes afilades. Hèracles no s'hi podia apropar sense ser greument ferit, per la qual cosa la deessa Atena li va regalar uns cròtals màgics. En fer sonar els instruments de bronze, el soroll insuportable va forçar les aus a aixecar el vol aterrides. Mentres estaven a l'aire, l'heroi va aprofitar el moment per abatte-les amb les seves fletxes de manera precisa." data-p="No tenen cap presència al film. L'ús d'objectes màgics divins, com els cròtals d'Atena, no es mostra; a la pel·lícula, Hèracles confia gairebé exclusivamente en la seva força física." style="top: 49.47%; left: 40.79%;"></div>
    <div class="punto" data-t="7. Toro de Creta" data-d="Aquest animal, enviat originalment per Posidó, s'havia tornat completament boig i destructiu a l'illa de Creta. Hèracles va viatjar fins allí amb el permís del rei Minos per fer-se càrrec del perillós animal. Es va enfrontar al toro en un combat cos a cos, demostrant una força física que superava la del mateix animal. Després d'una lluita ferotge, va aconseguir domar-lo, lligar-lo i transportar-lo viu a través del mar fins a Micenes." data-p="No s'inclou a la versió cinematogràfica. Tot i ser una tasca emblemàtica de força, la pel·lícula no mostra cap encontre amb el toro de Creta ni cap menció al rei Minos." style="top: 81.27%; left: 53.35%;"></div>
    <div class="punto" data-t="8. Les eugues de Diomedes" data-d="Les quatre eugues del rei Diomedes de Tràcia eren famoses per devorar carn humana, incloent-hi els nàufrags que arribaven a les seves costes. Hèracles va aconseguir vèncer els cuidadors i el tirà rei Diomedes durant un violent enfrontament. En un acto de justícia poètica, l'heroi va llançar el mateix rei a les seves eugues perquè fossin alimentades amb ell. Al devorar el responsable de la seva brutalitat, las bèsties es van calmar immediatament." data-p="Aquesta tasca és totalment eliminada a la pel·lícula de Disney. La versió animada omet les històries més fosques i violentes del mite original per mantenir un to més apte per a tots els públics." style="top: 11.19%; left: 72.18%;"></div>
    <div class="punto" data-t="9. El cinturó d'Hipòlita" data-d="La reina de les amazones, Hipòlita, posseïa un cinturó màgic que simbolitzava el seu poder, atorgat pel déu Ares. Ella va accedir voluntàriament a lliurar-lo a Hèracles, pero Hera va difondre el fals rumor que ell venia a segrestar-la. Això va provocar un enfrontament sagnant entre Hèracles i les guerreres amazones a causa d'un malentès polític. Hèracles es va veure obligat a lluitar contra elles per sobreviure i prendre el cinturó por la força." data-p="Disney no representa aquest episodi al llargmetratge. La figura de les amazones no apareix i la trama se centra exclusivament en l'ascens d'Hèracles com a heroi a Grècia sota la supervisió de Filoctetes." style="top: 18.85%; left: 82.11%;"></div>
    <div class="punto" data-t="10. El bestiar de Geríon" data-d="Geríon era un gegant de tres cossos que vivia a l'illa d'Eriteia, a l'extrem occidental del món conegut. Després d'un viatge èpic on va aixecar les Columnes d'Hèracles, l'heroi es va enfrontar els guardians del gegant. Va derrotar el gos de dos caps Ortros i el pastor abans d'enfrontar-se al mateix gegant Geríon. Va aconseguir abatte el gegant amb una fletxa enverinada amb la sang de l'Hidra de Lerna." data-p="Disney omet completament aquest viatge a l'extrem del món. L'aspecte geogràfic i l'èpica del viatge són substituïts por una narració centrada en ciutats gregues idealitzades on Hèracles és ja un heroi consagrat." style="top: 78.33%; left: 17.26%;"></div>
    <div class="punto" data-t="11. Les pomes de les Hespèrides" data-d="Aquestes pomes daurades donaven la immortalitat i estaven custodiades en un jardí secret per un drac etern. Hèracles va convèncer el tità Atlas, que sostenia el cel, perquè les aconseguís mentre ell carregava amb el pes del món. Quan Atlas va tornar, va intentar enganyar-lo per no recuperar el pes del firmament, pero Hèracles el va retornar com un altre engany. Va fingir necessitar un coixí per aconseguir el pes, permetent que Atlas tornés a carregar el cel mentre ell fugia." data-p="Aquest mite, que implica el tità Atlas i la recerca de la immortalitat, no apareix a la pel·lícula. Disney simplifica la trama de manera que la immortalitat d'Hèracles és un tema nat en la seva pròpia naturalesa divina, no un objecte a aconseguir mitjançant tasques." style="top: 82.45%; left: 22.49%;"></div>
    <div class="punto" data-t="12. El Ca Cèrber — Ploutonion d'Eleusis" data-d="L'últim trabalho va ser capturar el gos de tres caps que custodiava les portes de l'Inframón. Amb permís d'Hades, l'heroi va descendir als inferns usant només la seva força bruta, prohibint-se usar armes. Mitjançant una clau de lluita, va sotmetre el guardià de l'Hades fins que la bèstia es va rendir por complet. Va portar el gos davant Euristeu, qui, en veure'l, es va aterroritzar tant que li va suplicar que el tornés a la seva llar." data-p="A la pel·lícula, Cèrber és la mascota còmica de l'Hades. Hèracles no el captura com a part d'un càstig, sinó que es troben en un context diferent. Cèrber actua més com un gos domèstic que com el temible guardià del món dels morts del mite original." style="top: 49.0%; left: 46.76%;"></div>
</div>
</div>

<!-- ────────────── SECCIÓN PERSONAJES COMPLETA (SIN ERRORES DE JAVASCRIPT) ────────────── -->
<div style="margin: 40px auto; text-align: center;">
<h2 style="color: #d4af37; margin-bottom: 10px;">Personatges principals: Mite vs pel·lícula</h2>
<div class="gallery">
    
    <!-- 1. HÈRCULES ADULT -->
    <div class="char-card" id="card-hercules-adulto" onclick="lanzarPaparazzis(); abrirPersonaje('hercules_adulto');">
        <img src="{{ url_for('static', filename='hercules.webp') }}">
        <div class="char-info"><h3>Hèrcules</h3></div>
    </div>
    
    <!-- 2. HÈRCULES JOVE -->
    <div class="char-card" onclick="abrirPersonaje('hercules_joven');">
        <img src="{{ url_for('static', filename='herc.jpg') }}">
        <div class="char-info"><h3>Hèrcules Jove</h3></div>
    </div>
    
    <!-- 3. ZEUS -->
    <div class="char-card" onclick="abrirPersonaje('zeus');">
        <img src="{{ url_for('static', filename='zeus.webp') }}">
        <div class="char-info"><h3>Zeus</h3></div>
    </div>
    
    <!-- 4. MÈGARA -->
    <div class="char-card" onclick="abrirPersonaje('megara');">
        <img src="{{ url_for('static', filename='megara.jpg') }}">
        <div class="char-info"><h3>Mègara</h3></div>
    </div>
    
    <!-- 5. HERA -->
    <div class="char-card" onclick="abrirPersonaje('hera');">
        <img src="{{ url_for('static', filename='hera.jpg') }}">
        <div class="char-info"><h3>Hera</h3></div>
    </div>
    
    <!-- 6. FILOCTETES -->
    <div class="char-card" onclick="abrirPersonaje('filoctetes');">
        <img src="{{ url_for('static', filename='filoctetes.jpg') }}">
        <div class="char-info"><h3>Filoctetes</h3></div>
    </div>
    
    <!-- 7. PEGÀS -->
    <div class="char-card" onclick="abrirPersonaje('pegaso');">
        <img src="{{ url_for('static', filename='pegaso.jpg') }}">
        <div class="char-info"><h3>Pegàs</h3></div>
    </div>
    
    <!-- 8. LES MUSES -->
    <div class="char-card" onclick="abrirPersonaje('musas');">
        <img src="{{ url_for('static', filename='musas.webp') }}">
        <div class="char-info"><h3>Les Muses</h3></div>
    </div>
    
    <!-- 9. HADES -->
    <div class="char-card" onclick="abrirPersonaje('hades');">
        <img src="{{ url_for('static', filename='hades.webp') }}">
        <div class="char-info"><h3>Hades</h3></div>
    </div>
    
    <!-- 10. LES MOIRES -->
    <div class="char-card" onclick="abrirPersonaje('moires');">
        <img src="{{ url_for('static', filename='moira.jpg') }}">
        <div class="char-info"><h3>Les Moires</h3></div>
    </div>
    
</div>
</div>

<!-- ─── BASE DE DATOS DE TEXTOS SEGUROS (EVITA CHOQUES DE COMILLAS) ─── -->
<script>
const basePersonajes = {
    hercules_adulto: {
        titulo: "Hèrcules Adult / Heracles",
        mite: "Heracles representa l'arquetip pur de la tragèdia grega, la força bruta descontrolada i el patiment humà elevat a la divinitat (l'anomenada apoteosi). En la tradició clàssica d'autors com Eurípides o Sòfocles, no és un heroi net, sinó un personatge complex que neix fruit d'una infidelitat de Zeus, qui suplanta la identitat del mortal Amfitrió per jaure amb la reina Alcmena. Això deslliga la fúria malaltissa de la deessa Hera, qui el persegueix penalitzant-lo tota la vida. L'episodi més fosc es produeix quan Hera li indueix un atac de bogeria psicòtica violenta: Heracles confon la seva esposa Mègara i els seus propis fills amb monstres i els assassina amb les seves pròpies mans. Per purgar aquest crim de sang, l'Oracle de Delfos el condemna a rebaixar-se com a servent del seu covard cosí, el rei Euristeu de Micenes, qui li imposa els Dotze Treballs gairebé impossibles (com escorxar el Lleó de Nemea o capturar Cèrber). La seva mort és igual de tràgica: agonitza cremat viu pel verí de l'Hidra impregnat en una túnica per la seva segona esposa, Deianira, abans de ser finalment divinitzat a l'Olimp.",
        disney: "Disney reinventa per complet el personatge per adaptar-lo al públic infantil de finals dels noranta, transformant-lo en un superheroi clàssic, ingenu, pur, bondadós i fortament inspirat en Superman i les celebritats esportives modernes. Aquí s'elimina qualsevol rastre d'adulteri o infanticidi: és el fill legítim, estimat i desitjat dels reis de l'Olimp, Zeus i Hera. El conflicte neix quan és segrestat de nadó per Pena i Pànic sota les ordres d'Hades, que li subministren una poció per fer-lo mortal; com que es deixen l'última gota, conserva una força sobrehumana però perd la seva condició divina. La seva gran motivació al llong de la història no és el penediment ni la purga de cap assassinat, sinó trobar el seu lloc en el món i demostrar la seva vàlua a la Terra lluitant contra monstres per poder recuperar el seu estatus a l'Olimp. Al clímax de la pel·lícula, assoleix la immortalitat no per la força bruta, sinó per un acto de sacrifici pur d'amor en oferir la seva vida per salvar l'ànima de Meg de l'Stix, tot i que finalment tria renunciar a l'Olimp per viure com un mortal a la Terra."
    },
    hercules_joven: {
        titulo: "Hèrcules Jove",
        mite: "La infantesa i joventut de l'Heracles mitològic van estar marcades per exhibicions de força letals, la incomprensió del seu entorn i un caràcter altament volàtil i perillós. Sent només un nadó de bressol de pocs mesos, va heure de defensar-se sol quan la deessa Hera va enviar dues serps gegantines per estrangular-lo; el petit les va agafar i les va estrangular amb les seves pròpies mans rient. No obstant això, la seva falta de control emocional va provocar grans desgràcies familiars durant la seva educació: quan el seu mestre de música, Linos (germà d'Orfeu), el va renyar i colpejar lleument per no tocar bé la lira, Heracles va patir un atac d'ira, va agafar l'instrument musical i va colpejar el cap del mestre amb tanta violència que el va matar a l'acte. Terroritzat pel perill que el noi representava per a la societat i per evitar futures tragèdies a la ciutat, el seu pare adoptiu Amfitrió es va veure obligat a desterrar-lo al camp, on va passar la seva adolescència aïllat cuidant ramats de bous i caçant el lleó de Citeró.",
        disney: "En la versió animada de Disney, la violència s'elimina del tot i el jove Hèrcules es converteix en l'arquetip clàssic de l'adolescent incompès, marginat i maldestre que pateix bullying per ser diferent. És un noi prim, de gran cor i bona fe, però que causa autèntiques catàstrofes urbanes de forma totalment involuntària perquè el seu cos no sap mesurar l'enorme força mística que posseeix de naixement (l'escena on destreu completament els pilars de l'àgora del poble en intentar recollir un disc n'és l'exemple principal). Els seus pares adoptius a la Terra, Amfitrió i Alcmena, el protegeixen amb un amor infinit davant els insults dels vilatans, fins que en fer els divuit anys decideixen revelar-li la veritat sobre el seu origen diví entregant-li el medalló d'or amb el símbol dels déus que portava quan el van trobar, actuant com el detonant perquè el jove emprengui el seu viatge iniciàtic cap al temple de Zeus."
    },
    zeus: {
        titulo: "Zeus, el Rei del Cosmos",
        mite: "El Zeus de la mitologia clàssica i de les obres d'Homer és el monarca suprem del cosmos, carismàtic però caracteritzat per un temperament autoritari, gelós del seu poder i lligat a una infinitat d'enganys i aventures amoroses extracunjugals. Per saciar els seus desitjos i esquivar el control de la seva esposa Hera, utilitzava constantment la seva capacitat de metamorfosi per enganyar dones mortals, nimfes i deesses per igual: es va transformar en pluja d'or per a Dànae, en cigne per a Leda, en brau blanc per a Europa i, en el cas de la mare d'Heracles (Alcmena), va suplantar directament la identitat física del seu marit, el general Amfitrió, allargant la nit mística de la concepció durant tres dies sencers. No exercia com un pare monògam ni especialment protector amb els seus fills bastards: tot i que estimava Heracles, permetia que el destí i els càstigs d'Hera s'executessin sobre ell per no trencar l'equilibri del dret diví, intervenint només en comptades ocasions i actuant més com un jutge còsmic fred que com una figura paternal amorosa.",
        disney: "La pel·lícula de Disney fa una neteja radical i absoluta de la imatge de Zeus per adaptar-la al model de pare de família ideal occidental de l'època: un rei fet de llum blanca i radiant, bromista, extravertit, generós i profundament afectuós. S'eliminen totes les seves infidelitats i es reconverteix la seva relació amb la seva esposa Hera en un matrimoni monògam, idíl·lic, feliç i completament sa, on tots dos comparteixen de la mà el dolor pel segrest del seu fill estimat. En lloc de desentendre's del noi a la Terra, el Zeus de Disney actua com un guia espiritual constant, un oracle moral i un mentor de valors des d'una estàtua monumental de marbre que pren vida en el seu temple de la Terra. És ell qui dicta les normes i ensenya al seu fill que la vàlua d'un heroi no es mesura per la grandària de la seva força o la seva fama, sinó per la força del seu cor. Al final, es mostra com un pare orgullós que plora d'alegria i celebra el retorn de l'heroi."
    },
    megara: {
        titulo: "Mègara (Meg)",
        mite: "En els textos clàssics grecs, Mègara és la filla gran del rei Creont de Tebes. És lliurada en matrimoni a Heracles com un premi d'honor i gratitud pública després que l'heroi derrotés l'exèrcit d'Ergin, salvant la ciutat de Tebes d'un tribut humiliant i opressor. La seva història dins la mitologia és una de les més fosques, tràgiques i colpejants de l'antiguitat. Després d'anys de viure un matrimoni feliç, estable i de donar a llum diversos fills (el nombre varia segons la font entre tres i vuit), Mègara es converteix en la víctima directa de la maledicció de bogeria que la deessa Hera llança sobre Heracles per venjança. L'heroi, completament fora de si i patint al·lucinacions severes on creu lluitar contra monstres de l'Inframón, agafa el seu arc i la seva maça i la mata a ella i a tots els seus nens a sang freda dins del seu propi palau. En algunes versions del mite, Mègara mor en l'atac; en d'altres, sobreviu a la massacre però queda tan trencada psicològicament que acaba sent lliurada al nebot de l'heroi, Iolau, quan Heracles marxa a complir els seus treballs de purificació.",
        disney: "Disney transforma radicalment aquest personatge passiu i tràgic per construir un dels perfils femenins més rics, carismàtics, cínics, independents i madurs de tota la història de l'animació clàssica. La Meg de la pel·lícula és una dona desenganyada de la vida que arrossega un passat traumàtic de desamor: va vendre l'ús i la propietat de la seva ànima al déu Hades a canvi de salvar la vida del seu xicot d'aleshores, un home egoista que, un cop recuperat, la va abandonar per una altra dona. A causa d'això, Meg es veu obligada a treballar sota coacció com a espia, seductora i esca de l'Inframón, un rol del qual es penedeix profundament quan comença a conèixer la inexperiència, la innocència i l'honestedat brutal d'Hèrcules. Té un paper extremadament actiu i complex en la trama: utilitza el sarcasme com a mecanisme de defensa, rebutja el rol tradicional de damisel·la en perills i es rebel·la obertament contra el seu amo Hades per protegir l'heroi, arribant a sacrificar la seva pròpia vida en rebre l'impacte d'una columna per retornar-li els poders a Hèrcules."
    },
    hera: {
        titulo: "Hera, la Reina dels Déus",
        mite: "Hera és la deessa del matrimoni legítim, de la fidelitat familiar i, sense cap mena de dubte, la vilana central, implacable, freda i destructiva de toda la saga mítica d'Heracles. De fet, el mateix nom de l'heroi significa literalment «la glòria d'Hera», un títol irònic imposat per l'Oracle per intentar calmar la fúria de la deessa. Consumida per una gelosia malaltissa i un ressentiment etern a causa de les constants i humiliants infidelitats del seu marit Zeus, Hera jura fer de la vida d'Heracles un calvari insuportable des del mateix moment en què és engendrat. Retarda el seu naixement artificialment perquè el seu cosí Euristeu neixi abans i es quedi amb els drets del tron de Micenes, envia monstres a assassinar-lo quan és un nadó de bressol i és la ment intel·lectual d'orquestrar el brot de psicosi que el porta a massacrar la seva dona i fills. Cada monstre que combat, cada treball agònic que realitza i cada gota de sang que l'heroi vessa al llarg de la seva vida és el resultat directe d'un pla minuciosament dissenyat per la fúria de la reina de l'Olimp.",
        disney: "En un dels girs argumentals més radicals, xocants i sorprenents de l'adaptació cinematogràfica de Disney, la figura d'Hera experimenta una inversió de 180 graus: passa de ser la botxina implacable i assassina psicològica de l'heroi a esdevenir la seva mare biològica, amorosa, dolça i completament abnegada. Se la dissenya com una deessa daurada i radiant, feta de tons rosats i pastels, amb un caràcter profundament maternal que pateix intensament quan el seu estimat nadó és robat del seu bressol olímpic pels sequaços d'Hades. Durant tota la pel·lícula, lluny d'enviar-li monstres o malediccions per destruir-lo, apareix al costat de Zeus recolzant amb orgull i anhel les missions i l'entrenament del seu fill a la Terra. Al final de la pel·lícula, el rep amb llàgrimes de pura felicitat, abraçades càlides i gestos plens de tendresa quan Hèrcules finalment demostra el seu valor i recupera la seva divinitat a las portes del palau celestial."
    },
    filoctetes: {
        titulo: "Filoctetes (Fil)",
        mite: "En la mitologia clàssica de Grècia, Filoctetes no és una criatura fantàstica, ni un híbrid, ni té res a veure amb els sàtirs. És un príncep completament humà, fill del rei Peant, monarca de Tessàlia, i posteriorment reconegut com un dels arquers més letals, precisos i cèlebres de tota la història grega. Era un jove company d'aventures, soldat fidel i amic íntim d'Heracles. La seva relació arriba al punt culminant durant la mort de l'heroi: quan Heracles s'estava morint entre dolors insuportables i crits agònics per culpa de la túnica enverinada i va demanar desesperadament que algú encengués la seva pira funerària a la muntanya per acabar amb el seu patiment, tots els presents van fugir aterroritzats. Filoctetes va ser l'únic que va tenir la pietat, el valor i la lleialtat d'encendre el foc per cremar el cos del seu amic. Com a agraïment etern per aquest acte de compassió, Heracles li va heretar abans de morir el seu cèlebre arc i les seves fletxes impregnades amb el verí mortal de l'Hidra de Lerna, unes armes que anys més tard serien totalment imprescindibles perquè els grecs poguessin guanyar la Guerra de Troia.",
        disney: "Disney descarta per complet la naturalesa humana del personatge i realitza una fusió creativa de conceptes de la mitologia: agafa la identitat visual del sàtir Silè (l'ancià, còmic i calb acompanyant del déu Dionís) i li assigna les funcions històriques del centaure Quiró (l'entrenador real, noble i savi de grans herois clàssics com Aquil·les, Jàson o Teseu) per crear un personatge completament nou batejat com a Filoctetes. El Fil de l'animació és un sàtir vell, baixet, rondinaire, obsessionat amb perseguir nimfes i profundament frustrat amb la seva feina perquè tots els seus grans alumnes del passat van acabar fracassant de manera tràgica o absurda (com quan recorda el taló d'Aquil·les). Funciona com una paròdia clàssica dels entrenadores de boxa de les pel·lícules de Hollywood (com el Mickey de Rocky). Modela el cos de l'heroi a través d'entrenaments durs i exigents rítmics, esdevenint el seu principal suport emocional, el seu mànager de relacions públiques a Tebes i la seva consciència còmica."
    },
    pegaso: {
        titulo: "Pegàs",
        mite: "Dins el corpus dels mites grecs clàssics, Pegàs és un cavall alat d'origen salvatge, indomable i completament diví. Té un dels naixements més grotescs de la mitologia: neix directament del coll tallat de la gòrgona Medusa en el moment exacte en què l'heroi Perseu la decapita amb la seva espasa de diamant. Pegàs no té absolutament cap mena de relació, amistat, vínculo ni contacte de cap tipus amb Heracles en cap de les sagues literàries de l'antiguitat. L'autèntic, únic i cèlebre genet de Pegàs va ser l'heroi Bel·lerofont, qui va aconseguir domar la criatura vora la font de Pirene utilitzant una brida d'or màgica que li havia regalat la deessa Atena. Junts van viure grans gestes èpiques, com la famosa destrucció del monstre Quimera que escopia foc o la victòria contra les Amazones. Tanmateix, la seva història acaba molt malament: Bel·lerofont, cec d'arrogància i hibris (orgull desmesurat), va intentar volar amb el cavall fins al cim del Mont Olimp per viure amb els déus; Zeus, enfurismat per la seva gosadia, va enviar un tàvec que va picar el cavall, fent que Pegàs es botes i Bel·lerofont caigués al buit, quedant cec i esguerrat per sempre.",
        disney: "A la pel·lícula de Disney, Pegàs és despullat de la seva naturalesa salvatge i mítica per ser reconvertit en la fidel, entranyable i gelosa mascota d'Hèrcules des de la seva més tierna infantesa. S'elimina el seu origen sagnant vinculat a Medusa i es reconverteix en un regal de naixement creat directament por Zeus, qui barreja de forma màgica diversos tipus de núvols (un núvol de tempesta per a la crinera, un núvol de cotó per al cos i un núvol de marbre per a les potes) per donar-li forma de poltre alat i regalar-lo al seu fill nounat. El personatge està animat amb els patrons de comportament i la personalitat d'un gos fidel i protector: és extremadament expressiu, comunica les seves emocions a través d'orelles i esbufecs, és divertidament gelós quan apareix Mègara en escena, posseeix una gran intel·ligència i acompanya l'heroi en tots els seus viatges transmetent un relleu còmic i actuant com el seu principal mitjà de transport de combat aeri."
    },
    musas: {
        titulo: "Les Muses",
        mite: "En la religió de l'antiga Grècia, les Muses són les nou filles divines nascudes de la unió entre Zeus i Mnemòsine (la deessa de la memòria), concebudes durant nou nits consecutives per infondre el coneixement, l'art, la poesia, les ciències i la literatura a la civilització humana. Són divinitats solemnes, distants, elegants i immensament respectades que resideixen a les cimeres sagrades del Mont Parnàs o el Mont Helicó. Cadascuna d'elles governa una disciplina artística o científica estricta de forma molt severa (Cal·líope la poesia èpica, Clio la història, Erato la poesia lírica, Euterpe la música, Melpòmene la tragèdia, Polímnia la retòrica, Terpsícore la dansa, Talia la comèdia i Urània l'astronomia). Lluny de ser amigables, posseïen un orgull diví temible i castigaven com crueltat qualsevol mortal que goses desafiar el seu talent musical: com en el mite de les Pièrides, unes germanes que van intentar competir contra elles i a qui les Muses van transformar en garses com a càstig per la seva arrogància.",
        disney: "Disney redueix dràsticament el grup original de nou a cinc components (Cal·líope, Clio, Melpòmene, Terpsícore i Talia) i les sotmet a un procés de modernització cultural brillant, transformant-les en un cor musical d'estil Gòspel, Soul i R&B inspirat en les reines de la Motown dels anys seixanta. En lloc de transmetre la fredor o la solemnitat ritual de la tragèdia grega, aquestes Muses actuen com les narradores modernes, enèrgiques i divertides de la història de la pel·lícula. Pretenen des d'un inici trencar la solemnitat clàssica de les estàtues de marbre del museu d'introducció i aporten ritme, humor i trenquen constantment la quarta paret per cantar les lloances de les gestes de l'heroi. Funcionen com el fil conductor musical i narratiu de la pel·lícula, convertint la dura història de dolor i sang dels mites antics en una celebració pop dinàmica i plena de color."
    },
    hades: {
        titulo: "Hades, el Senyor dels Morts",
        mite: "En la religió i cosmologia de l'antiga Grècia, el déu Hades no representa en absolut la maldat, ni el pecat, ni té cap paral·lelisme amb el diable o el Satanàs de la tradició judeocristiana. És un dels tres grans fills de Cronos que, en repartir-se el cosmos amb els seus germans Zeus i Posidó, es queda amb el govern de l'Inframón (el regne invisible dels morts). És representat com un déu silenciós, buròcrata, just, ombrívol i extremadament sever que té la missió vital d'assegurar l'equilibri còsmic evitant que les ànimes dels morts s'escapin del seu regne o que els vius hi entrin sense permís. No té cap mena d'enveja dels poders del seu germà Zeus, està content amb el seu imperi subterrani i mai planeja cap mena d'invasió de l'Olimp per destronar-lo. De fet, quan Heracles descendeix a l'Inframón com a part de la seva dotzena missió, Hades el rep de manera totalment civilitzada, assenyada i respectuosa, i li concedeix el permís temporal per emportar-se el seu gos de tres caps, Cèrber, a la superfície amb la condició que el domi utilitzant només les seves pròpies mans i sense emprar cap tipus d'arma o armadura.",
        disney: "Disney altera per complet el teixit del mite religiós per transformar el déu dels morts en l'antagonista principal, el cervell criminal i el motor absolut de tota la història. El disseny de l'Hades de Disney es va inspirar de forma genial en un agent de talents de Hollywood o un venedor de cotxes usats de Wall Street, dotat d'un caràcter sarcàstic, manipulador, addicte a parlar ràpid, tancar contractes enganyosos i amb un cabell de flames de foc blau que es torna completament vermell eruptiu quan pateix atacs de ràbia histèrica. Odia profundament el seu lloc de treball a l'Inframón perquè el considera fosc, depriment i ple de morts, i per això planeja un op d'estat còmic i bèl·lic per destronar Zeus alliberant els vells Titans que estaven tancats sota l'oceà. Per evitar que es compleixi una profecia de les Moires que indica que el nadó Hèrcules arruïnarà el seu pla d'invasió, dissenya el complot de segrest i enverinament de l'heroi, actuant com el vilà corporatiu perfecte."
    },
    moires: {
        titulo: "Les Moires",
        mite: "En la mitologia i filosofia gregues, les Moires (anomenades Parques en la tradició romana) són les divinitats abstractes, independents, implacables i absolutes que regeixen el destí (l'Ananke) de tots els éssers vius de l'univers, inclosos els propis déus del Mont Olimp. Són representades com tres dones ancianes, silencioses i solemnes: Cloto, la germana jove que fila el fil de la vida amb la seva roca; Làquesis, la germana mitjana que mesura la longitud d'aquest fil amb una vara decidint la sort i les experiències de cada ésser; i Àtropos, la germana gran i implacable que talla el fil com unes tisores d'or triant el moment exacte de la mort de l'individu. No tenen preferències personals, són absolutament neutrals, incorruptibles i completament alienes a les pregàries humans; ningú, ni tan sols el mateix Zeus amb tot el seu poder de llamps, té la capacitat de canviar o modificar els decrets irrevocables del seu fil del destí un cop ha estat mesurat.",
        disney: "A la pel·lícula de Disney, les Moires pateixen un procés de fusió mitològica molt marcat: se les uneix estructuralment amb les Gràees (les tres jueves ancianes del mite de Perseu que vivien a les coves fosques i compartien un sol ull i una sola dent per a totes tres). Se les presenta com unes criatures grotesques, tenebroses, amb nassos afilats i un aspecte de bruixes clàssiques que treballen en estreta connivència i complicitat amb Hades, a qui revelen el futur mitjançant les visions màgiques que projecta el seu ull compartit. Tot i que conserven la seva funció mística i mecànica de tallar el fil de la vida dels mortals (com es veu a l'escena de la mort del soldat a la guerra), perden del tot la seva neutralitat clàssica, la seva independència cosmològica i la seva dignitat sagrada, actuant pràcticament com si fossin oracles privats i aliades conspiradores integrades dins de la línia de producció burocràtica de l'Inframón d'Hades."
    }
};

function abrirPersonaje(clave) {
    const p = basePersonajes[clave];
    if (!p) return;
    
    // Si tu función original se llama 'obrir', le pasamos los datos limpios de la base de datos
    // Estructura de tu función: obrir(Títol, TextMite, TextDisney)
    obrir(p.titulo, p.mite, p.disney);
}
</script>
<!-- ───────────────────────────────────────────────────────────────────────────────────── -->

<div class="quiz-section">
  <div style="background:white; padding:20px; border-radius:12px; color:black;">
    <h2 style="margin-top:0;">🧠 Quiz: Posa't a prova!</h2>
    
    <p style="margin-bottom:2px; font-weight:bold;">El teu camí cap a l'Olimp:</p>
    <div class="progress-container">
        <div id="quiz-progress" class="progress-bar"></div>
    </div>
    
    <div id="quiz">
        <div id="q1" style="margin-bottom: 15px;">
            <p>1. Quin és el nom real de l'heroi segons el mite grec?</p>
            <button onclick="verificarPregunta(1, 'Hèrcules', this)">Hèrcules</button> 
            <button onclick="verificarPregunta(1, 'Heracles', this)">Heracles</button>
        </div>
        <div id="q2" style="margin-bottom: 15px;">
            <p>2. Qui és la mare d'Hèracles a la mitologia?</p>
            <button onclick="verificarPregunta(2, 'Alcmena', this)">Alcmena</button> 
            <button onclick="verificarPregunta(2, 'Hera', this)">Hera</button>
        </div>
        <div id="q3" style="margin-bottom: 15px;">
            <p>3. A quin mite pertany originalment Pegàs?</p>
            <button onclick="verificarPregunta(3, 'Teseu', this)">Teseu</button>
            <button onclick="verificarPregunta(3, 'Bellerofont', this)">Bel·lerofont</button> 
        </div>
        <div id="q4" style="margin-bottom: 15px;">
            <p>4. Quin és el paper de Mègara en el mite original?</p>
            <button onclick="verificarPregunta(4, 'Aliada', this)">Aliada cínica</button>
            <button onclick="verificarPregunta(4, 'Victima', this)">Víctima passiva</button> 
        </div>
        <div id="q5" style="margin-bottom: 15px;">
            <p>5. Què significa el nom "Hèracles"?</p>
            <button onclick="verificarPregunta(5, 'Gloria', this)">Glòria d'Hera</button> 
            <button onclick="verificarPregunta(5, 'Força suprema', this)">Força suprema</button>
        </div>
        <div id="q6" style="margin-bottom: 15px;">
            <p>6. Qui són Pena i Panic a la pel·lícula de Disney?</p>
            <button onclick="verificarPregunta(6, 'Titans', this)">Els Titans de la tempesta</button>
            <button onclick="verificarPregunta(6, 'Esbirros', this)">Els esbirros còmics d'Hades</button> 
        </div>
        <div id="q7" style="margin-bottom: 15px;">
            <p>7. Quants treballs va haver de realitzar l'heroi en la mitologia grega?</p>
            <button onclick="verificarPregunta(7, '12', this)">12 treballs</button> 
            <button onclick="verificarPregunta(7, '10', this)">10 treballs</button>
        </div>
        <div id="q8" style="margin-bottom: 15px;">
            <p>8. Quin personatge de Disney està basat en la unió del centaure Quiró i el sàtir Silen?</p>
            <button onclick="verificarPregunta(8, 'Nessus', this)">El centaure Nessus</button>
            <button onclick="verificarPregunta(8, 'Filoctetes', this)">Filoctetes (Fil)</button> 
        </div>
        <div id="q9" style="margin-bottom: 15px;">
            <p>9. Com neixen els Titans a la mitologia clàssica?</p>
            <button onclick="verificarPregunta(9, 'Fills', this)">Són els fills primordials de Gea i Urà</button> 
            <button onclick="verificarPregunta(9, 'Creacions', this)">Són monstres creats directament per Hades</button>
        </div>
        <div id="q10" style="margin-bottom: 15px;">
            <p>10. Quina és la condició que posa Hades a Hèrcules per recuperar l'ànima de Meg?</p>
            <button onclick="verificarPregunta(10, 'Força', this)">Renunciar a la seva força durant 24 hores</button> 
            <button onclick="verificarPregunta(10, 'Immortalitat', this)">Renunciar per sempre a la seva immortalitat</button>
        </div>
        <div id="q11" style="margin-bottom: 15px;">
            <p>11. Quin monstre mitològic té la capacitat de regenerar i duplicar els seus caps tallats?</p>
            <button onclick="verificarPregunta(11, 'Quimera', this)">La Quimera de Licia</button>
            <button onclick="verificarPregunta(11, 'Hidra', this)">L'Hidra de Lerna</button> 
        </div>
        <div id="q12" style="margin-bottom: 15px;">
            <p>12. Qui canta i narra la història d'Hèrcules a la pel·lícula de Disney?</p>
            <button onclick="verificarPregunta(12, 'Muses', this)">Les Muses del destí i les arts</button> 
            <button onclick="verificarPregunta(12, 'Zeus', this)">El propi Zeus des de l'estàtua</button>
        </div>
        <div id="q13" style="margin-bottom: 15px;">
            <p>13. Com mor finalment l'Hèrcules del mite grec?</p>
            <button onclick="verificarPregunta(13, 'Vell', this)">Mor de vell governant el seu propi regne</button>
            <button onclick="verificarPregunta(13, 'Toxina', this)">Enverinat per la sang del centaure Nessus</button> 
        </div>
    </div>
    <h3 id="quiz-veredicto" style="color:#0284c7; text-align:center; margin-top:20px;"></h3>
    
    <div id="form-diploma" style="display:none; text-align:center; padding: 15px; border: 2px dashed #ca8a04; border-radius: 10px; background: #fef08a;">
        <h4>📜 Reclama el teu Diploma d'Heroi!</h4>
        <form action="/descargar-diploma" method="GET" target="_blank">
            <input type="text" name="nombre" placeholder="Escriu el teu nom complet" required style="padding:10px; border-radius:5px; border:1px solid #ccc; width:60%; margin-bottom:10px;"><br>
            <button type="submit" style="background:#ca8a04; color:white; padding:10px 20px;">Descarregar Diploma PDF</button>
        </form>
    </div>
  </div>

  <div class="leaderboard">
      <h3>🏆 Classificació</h3>
      <div class="leaderboard-row"><span>1. Pegàs 🐴</span><span>13/13</span></div>
      <div class="leaderboard-row"><span>2. Filoctetes 🐐</span><span>10/13</span></div>
      <div class="leaderboard-row" id="user-row-score"><span>3. Tu ⚡</span><span id="user-score-val">0/13</span></div>
      <div class="leaderboard-row"><span>4. Hades 🔥</span><span>3/13</span></div>
  </div>
</div>

<div style="background: linear-gradient(135deg, #0d2040 0%, #1a365d 100%); border: 3px solid #ffcc00; padding: 35px; border-radius: 20px; margin: 40px auto; max-width: 850px; box-shadow: 0px 0px 25px rgba(255, 204, 0, 0.4); display: flex; flex-wrap: wrap; gap: 30px; align-items: center; justify-content: center; font-family: sans-serif; position: relative; z-index: 5;">
    
>

    <div style="flex: 2; min-width: 300px; text-align: left; background: rgba(255, 255, 255, 0.05); padding: 20px; border-radius: 15px; border: 1px solid rgba(244, 143, 177, 0.2); backdrop-filter: blur(5px);">
        <h2 style="color: #ff9900; font-size: 26px; margin-bottom: 10px; text-transform: uppercase; letter-spacing: 1px; font-family: sans-serif; text-shadow: 0 2px 4px rgba(0,0,0,0.4);">
            🎭 OBRA COMPLETA EN DIRECTE
        </h2>
        
        <p style="color: #f3e5f5; font-size: 15px; line-height: 1.6; margin-bottom: 20px; font-family: sans-serif;">
            Accés a la gravació íntegra de la producció de teatre musical d'Hèrcules. El projecte s'ha adaptat als formats digitals actuals oferint la visualització completa del muntatge escènic, les coreografies i la interpretació en directe.
        </p>

        <a href="https://youtu.be/UB_hyMZc4mw" target="_blank" style="display: inline-block; background: linear-gradient(135deg, #ff9900 0%, #ffcc00 100%); color: #000; font-weight: bold; font-size: 16px; padding: 12px 28px; border-radius: 50px; text-decoration: none; text-transform: uppercase; transition: all 0.3s ease; box-shadow: 0px 4px 15px rgba(255, 153, 0, 0.4); font-family: sans-serif;"
           onmouseover="this.style.background='linear-gradient(135deg, #9c27b0 0%, #ab47bc 100%)'; this.style.color='#fff'; this.style.transform='scale(1.05)'; this.style.boxShadow='0px 4px 15px rgba(156, 39, 176, 0.6)';"
           onmouseout="this.style.background='linear-gradient(135deg, #ff9900 0%, #ffcc00 100%)'; this.style.color='#000'; this.style.transform='scale(1)'; this.style.boxShadow='0px 4px 15px rgba(255, 153, 0, 0.4)';">
            ▶️ VEURE OBRA SENCERA
        </a>
    </div>
</div>

</div> <div id="modal" class="modal"><div class="modal-content"><span class="close" onclick="tancar()">&times;</span><h2 id="mTitle"></h2><div id="mText"></div></div></div>

<audio id="musicaAmbiente" loop><source src="/static/musica.mp3" type="audio/mpeg"></audio>
<audio id="audioHades"><source src="/static/hades_grito.mp3" type="audio/mpeg"></audio>
<audio id="audioFans"><source src="https://assets.mixkit.co/active_storage/sfx/1672/1672-84.wav" type="audio/wav"></audio>

<div class="panic-button" onclick="botonPanicoHades()">🔥</div>

<script>
    let respuestasCorrectas = 0;
    let preguntasRespondidas = 0;
    const preguntasRespondidasLog = {};

    // --- CANVAS PER AL RASTRE DE FOC BLAU ---
    const canvas = document.getElementById('fireCanvas');
    const ctx = canvas.getContext('2d');
    let particlesArray = [];
    let isUnderworld = false;

    function resizeCanvas() {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    }
    window.addEventListener('resize', resizeCanvas);
    resizeCanvas();

    class Particle {
        constructor(x, y) {
            this.x = x;
            this.y = y;
            this.size = Math.random() * 12 + 4;
            this.speedX = Math.random() * 2 - 1;
            this.speedY = Math.random() * -3 - 1;
            this.color = `rgba(${Math.floor(Math.random()*50)}, ${Math.floor(Math.random()*150 + 100)}, 255, 0.8)`;
        }
        update() {
            this.x += this.speedX;
            this.y += this.speedY;
            if (this.size > 0.2) this.size -= 0.15;
        }
        draw() {
            ctx.fillStyle = this.color;
            ctx.beginPath();
            ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
            ctx.fill();
        }
    }

    window.addEventListener('mousemove', function(e) {
        if (!isUnderworld) return;
        for(let i=0; i<3; i++) {
            particlesArray.push(new Particle(e.clientX, e.clientY));
        }
    });

    function animateParticles() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        if (isUnderworld) {
            for (let i = 0; i < particlesArray.length; i++) {
                particlesArray[i].update();
                particlesArray[i].draw();
                if (particlesArray[i].size <= 0.2) {
                    particlesArray.splice(i, 1);
                    i--;
                    if (i < 0) i = 0;
                }
            }
        }
        requestAnimationFrame(animateParticles);
    }
    animateParticles();

    function toggleMode() { 
        document.body.classList.toggle('dioses'); 
        document.body.classList.toggle('mortals'); 
        
        isUnderworld = document.body.classList.contains('dioses');
        canvas.style.display = isUnderworld ? 'block' : 'none';
        if(!isUnderworld) particlesArray = [];
    }
    
    function reproducirAudio() { 
        var a = document.getElementById("musicaAmbiente"); 
        a.paused ? a.play() : a.pause(); 
    }
    
    function discover(){ 
        const p = ["Hèrcules", "Zeus", "Hades", "Mègara", "Filoctetes", "Pena", "Hera", "Panic", "Alcmena", "Pegàs" , "Musa" ]; 
        document.getElementById('resultado').innerText = "Ets en/la " + p[Math.floor(Math.random()*p.length)] + "!"; 
    }

    function obrir(titol, mito, peli){
        document.getElementById('mTitle').innerText = titol;
        document.getElementById('mText').innerHTML = '<h3>🏛️ Mitologia</h3><p>'+mito+'</p><h3>🎬 Pel·lícula</h3><p>'+peli+'</p>';
        document.getElementById('modal').style.display = 'flex';
    }
    
    function tancar(){
        document.getElementById('modal').style.display = 'none';
    }

    document.querySelectorAll('.punto').forEach(punto => {
        punto.addEventListener('click', function() {
            obrir(this.getAttribute('data-t'), this.getAttribute('data-d'), this.getAttribute('data-p'));
        });
    });

    // --- 📸 MECÀNICA PAPARAZZI ARREGLADA AMB CAPA SUPERIOR ---
    function lanzarPaparazzis() {
        const audioFans = document.getElementById("audioFans");
        const paparazziLayer = document.getElementById("paparazzi-layer");
        
        audioFans.currentTime = 0;
        audioFans.play();

        paparazziLayer.classList.add('flash-effect');
        
        setTimeout(() => {
            paparazziLayer.classList.remove('flash-effect');
        }, 1500);
    }

    // --- QUIZ ACTUALITZAT A 13 PREGUNTES ---
    function verificarPregunta(numPregunta, resposta, botonPresionado) {
        if (preguntasRespondidasLog[numPregunta]) return; 
        
        const correctes = {
            1: 'Heracles', 2: 'Alcmena', 3: 'Bellerofont', 4: 'Victima', 5: 'Gloria',
            6: 'Esbirros', 7: '12', 8: 'Filoctetes', 9: 'Fills', 10: 'Força',
            11: 'Hidra', 12: 'Muses', 13: 'Toxina'
        };
        preguntasRespondidasLog[numPregunta] = true;
        preguntasRespondidas++;

        const contenedorPregunta = botonPresionado.parentElement;
        const botones = contenedorPregunta.querySelectorAll('button');
        botones.forEach(btn => btn.disabled = true);

        if (correctes[numPregunta] === resposta) {
            respuestasCorrectas++;
            botonPresionado.style.background = "#22c55e";
            botonPresionado.style.color = "white";
        } else {
            botonPresionado.style.background = "#ef4444";
            botonPresionado.style.color = "white";
        }

        const porcentaje = (preguntasRespondidas / 13) * 100;
        document.getElementById('quiz-progress').style.width = porcentaje + "%";
        document.getElementById('user-score-val').innerText = respuestasCorrectas + "/13";

        if (preguntasRespondidas === 13) {
            let mensajeFinal = "";
            if (respuestasCorrectas === 13) {
                mensajeFinal = "🏆 Puntuació: 13/13. Benvingut a l'Olimp, Déu Suprem!";
                document.getElementById('user-row-score').style.color = "#ca8a04"; 
                
                document.body.classList.remove('mortals', 'dioses');
                document.body.classList.add('heroe-supremo');
                
                var end = Date.now() + (15 * 1000);
                var colors = ['#facc15', '#eab308', '#ffffff', '#ca8a04'];

                (function frame() {
                  confetti({ particleCount: 3, angle: 60, spread: 55, origin: { x: 0, y: 0.8 }, colors: colors });
                  confetti({ particleCount: 3, angle: 120, spread: 55, origin: { x: 1, y: 0.8 }, colors: colors });
                  if (Date.now() < end) requestAnimationFrame(frame);
                }());

                document.getElementById('form-diploma').style.display = 'block';

            } else if (respuestasCorrectas >= 8) {
                mensajeFinal = "🛡️ Puntuació: " + respuestasCorrectas + "/13. Ets un Heroi de dret, culturalment fort.";
            } else {
                mensajeFinal = "💀 Puntuació: " + respuestasCorrectas + "/13. Ets un mortal comú. Torna a l'Inframón.";
            }
          document.getElementById('quiz-veredicto').innerText = mensajeFinal;
        }
    }

    function botonPanicoHades() {
        const audioHades = document.getElementById("audioHades");
        if (audioHades) {
            audioHades.currentTime = 0; 
            audioHades.play();
        }
        
        document.body.classList.add('tremor-effect');
        setTimeout(() => {
            document.body.classList.remove('tremor-effect');
        }, 2500); 
    }
</script>
</body>
</html>
"""
  # === INYECTAR EL JUEGO DE PEGASO SIN ROMPER EL STRING COMPLETO ===
    codigo_juego = """
    <hr style="border: 0; height: 1px; background: linear-gradient(to right, transparent, #d4af37, transparent); margin: 50px 0;">
    <div style="margin: 40px auto; max-width: 600px; text-align: center; font-family: sans-serif; position: relative; z-index: 5;">
        <h2 style="color: #d4af37; margin-bottom: 5px; text-transform: uppercase;">⚡ ¡Esquiva els raigs de Zeus! ⚡</h2>
        <p style="color: #bbb; font-size: 14px; margin-bottom: 15px;">
            Ajuda en <strong>Pegàs</strong> a esquivar els raigs celestials i recull les monedes de l'Olimp.<br>
            <span style="color: #d4af37; font-size: 13px;">Moure: Fletxes de l'esquerra (←) i dreta (→) o prem als costats del joc.</span>
        </p>
        <div style="display: flex; justify-content: space-between; background: #111; padding: 12px 20px; border-radius: 8px 8px 0 0; border: 2px solid #d4af37; border-bottom: none; color: white; font-weight: bold; font-family: monospace;">
            <div>Punts: <span id="scoreText">0</span></div>
            <div>Vides: <span id="livesText">❤❤❤</span></div>
        </div>
        <canvas id="gameCanvas" width="400" height="450" style="background: linear-gradient(to bottom, #0d2040, #111); border: 2px solid #d4af37; border-radius: 0 0 8px 8px; display: block; width: 100%; max-width: 100%; box-shadow: 0 10px 25px rgba(0,0,0,0.6);"></canvas>
        <button id="btnReiniciar" onclick="reiniciarJuego()" style="display: none; margin-top: 15px; background: #d4af37; color: black; border: none; padding: 10px 20px; font-weight: bold; border-radius: 5px; cursor: pointer; font-size: 16px; text-transform: uppercase;">Tornar a jugar 🔄</button>
    </div>
    <hr style="border: 0; height: 1px; background: linear-gradient(to right, transparent, #d4af37, transparent); margin: 50px 0;">
    """

    codigo_script = """
    // 🎮 MOTOR INTEGRAT DEL JOC ARCADE 🎮
    const gameCanvas = document.getElementById("gameCanvas");
    const gameCtx = gameCanvas.getContext("2d");
    let gameScore = 0; let gameLives = 3; let gameActive = true; let rayos = []; let monedas = []; let gameKeys = {};
    const pegaso = { x: gameCanvas.width / 2 - 20, y: gameCanvas.height - 65, width: 40, height: 40, speed: 6, color: "#fff" };
    const imgPegaso = new Image(); imgPegaso.src = "{{ url_for('static', filename='pegaso.jpg') }}";
    window.addEventListener("keydown", (e) => { gameKeys[e.key] = true; });
    window.addEventListener("keyup", (e) => { gameKeys[e.key] = false; });
    gameCanvas.addEventListener("mousedown", manejarControlTactil);
    gameCanvas.addEventListener("touchstart", manejarControlTactil);
    function manejarControlTactil(e) {
        if (!gameActive) return;
        const rect = gameCanvas.getBoundingClientRect();
        const clienteX = e.touches ? e.touches[0].clientX : e.clientX;
        const xRelativa = ((clienteX - rect.left) / rect.width) * gameCanvas.width;
        if (xRelativa < gameCanvas.width / 2) { pegaso.x -= 35; } else { pegaso.x += 35; }
    }
    function spawnRayos() {
        if (Math.random() < 0.045 + (gameScore * 0.001)) {
            rayos.push({ x: Math.random() * (gameCanvas.width - 15), y: -30, width: 10, height: 25, speed: 4 + Math.random() * 4 });
        }
    }
    function spawnMonedas() { if (Math.random() < 0.015) { monedas.push({ x: Math.random() * (gameCanvas.width - 20), y: -20, radius: 8, speed: 3 }); } }
    function actualizarJuego() {
        if (!gameActive) return;
        if (gameKeys["ArrowLeft"] && pegaso.x > 0) pegaso.x -= pegaso.speed;
        if (gameKeys["ArrowRight"] && pegaso.x < gameCanvas.width - pegaso.width) pegaso.x += pegaso.speed;
        for (let i = rayos.length - 1; i >= 0; i--) {
            rayos[i].y += rayos[i].speed;
            if (rayos[i].x < pegaso.x + pegaso.width && rayos[i].x + rayos[i].width > pegaso.x && rayos[i].y < pegaso.y + pegaso.height && rayos[i].y + rayos[i].height > pegaso.y) {
                rayos.splice(i, 1); gameLives--;
                document.getElementById("livesText").innerText = "❤".repeat(gameLives) + "💔".repeat(3 - gameLives);
                if (gameLives <= 0) { gameActive = false; document.getElementById("btnReiniciar").style.display = "inline-block"; }
                continue;
            }
            if (rayos[i].y > gameCanvas.height) { rayos.splice(i, 1); gameScore++; document.getElementById("scoreText").innerText = gameScore; }
        }
        for (let i = monedas.length - 1; i >= 0; i--) {
            monedas[i].y += monedas[i].speed;
            if (monedas[i].x > pegaso.x && monedas[i].x < pegaso.x + pegaso.width && monedas[i].y > pegaso.y && monedas[i].y < pegaso.y + pegaso.height) {
                monedas.splice(i, 1); gameScore += 10; document.getElementById("scoreText").innerText = gameScore; continue;
            }
            if (monedas[i].y > gameCanvas.height) { monedas.splice(i, 1); }
        }
    }
    function dibujarJuego() {
        gameCtx.clearRect(0, 0, gameCanvas.width, gameCanvas.height);
        try { gameCtx.drawImage(imgPegaso, pegaso.x, pegaso.y, pegaso.width, pegaso.height); } catch (e) { gameCtx.fillStyle = pegaso.color; gameCtx.fillRect(pegaso.x, pegaso.y, pegaso.width, pegaso.height); }
        for (let r of rayos) { gameCtx.beginPath(); gameCtx.moveTo(r.x + r.width/2, r.y); gameCtx.lineTo(r.x, r.y + r.height/2); gameCtx.lineTo(r.x + r.width, r.y + r.height/2); gameCtx.lineTo(r.x + r.width/2, r.y + r.height); gameCtx.closePath(); gameCtx.fillStyle = "#fffb00"; gameCtx.fill(); }
        for (let m of monedas) { gameCtx.beginPath(); gameCtx.arc(m.x, m.y, m.radius, 0, Math.PI * 2); gameCtx.fillStyle = "#d4af37"; gameCtx.fill(); gameCtx.closePath(); }
        if (!gameActive) {
            gameCtx.fillStyle = "rgba(0, 0, 0, 0.85)"; gameCtx.fillRect(0, 0, gameCanvas.width, gameCanvas.height);
            gameCtx.fillStyle = "#ef4444"; gameCtx.font = "bold 26px sans-serif"; gameCtx.textAlign = "center"; gameCtx.fillText("HAS CAIGUT!", gameCanvas.width / 2, gameCanvas.height / 2 - 10);
            gameCtx.fillStyle = "#fff"; gameCtx.font = "16px sans-serif"; gameCtx.fillText(`Puntuació: ${gameScore} punts`, gameCanvas.width / 2, gameCanvas.height / 2 + 25);
        }
    }
    function bucleJuego() { actualizarJuego(); spawnRayos(); spawnMonedas(); dibujarJuego(); requestAnimationFrame(bucleJuego); }
    function reiniciarJuego() { gameScore = 0; gameLives = 3; gameActive = true; rayos = []; monedas = []; document.getElementById("scoreText").innerText = "0"; document.getElementById("livesText").innerText = "❤❤ Res "; document.getElementById("btnReiniciar").style.display = "none"; }
    bucleJuego();
    """

    # Reemplazar e inyectar dinámicamente en el HTML original
    html_content = html_content.replace('</div> <div id="modal"', codigo_juego + '\n</div> <div id="modal"')
    html_content = html_content.replace('function botonPanicoHades() {', codigo_script + '\n    function botonPanicoHades() {')
    return render_template_string(html_content, prediccion=prediccion_hoy)


# --- GENERADOR DEL DIPLOMA EN PDF CORREGIT (SENSE EMOJIS NI CARÀCTERS CONFLICTIUS) ---
@app.route("/descargar-diploma")
def descargar_diploma():
    nombre_usuario = request.args.get('nombre', 'Heroi Anonim')

    # Neteja d'accents per evitar conflictes de codificació en fonts llatí-1 antigues del PDF
    reemplazos = {
        'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u',
        'à': 'a', 'è': 'e', 'ò': 'o', 'ï': 'i', 'ü': 'u',
        'Á': 'A', 'É': 'E', 'Í': 'I', 'Ó': 'O', 'Ú': 'U',
        'À': 'A', 'È': 'E', 'Ò': 'O', 'Ï': 'I', 'Ü': 'U', 'ç': 'c', 'Ç': 'C'
    }
    for orig, dest in reemplazos.items():
        nombre_usuario = nombre_usuario.replace(orig, dest)

    # Inicialitzar PDF horitzontal
    pdf = FPDF(orientation='L', unit='mm', format='A4')
    pdf.add_page()

    # Marc daurat ornamental estil hel·lènic
    pdf.set_line_width(2.0)
    pdf.set_draw_color(202, 138, 4)
    pdf.rect(10, 10, 277, 190) 
    
    pdf.set_line_width(0.5)
    pdf.rect(13, 13, 271, 184)

    # Títol del certificat
    pdf.ln(15)
    pdf.set_font("Helvetica", "B", 34)
    pdf.set_text_color(202, 138, 4)
    pdf.cell(0, 20, "DIPLOMA D'HEROI VERTADER", ln=True, align="C")
    
    pdf.ln(5)
    pdf.set_font("Helvetica", "I", 18)
    pdf.set_text_color(40, 40, 40)
    pdf.cell(0, 12, "L'altissim Consell del Mont Olimp certifica que el mortal:", ln=True, align="C")
    
    # Nom de l'usuari en lletres grans
    pdf.ln(10)
    pdf.set_font("Helvetica", "B", 28)
    pdf.set_text_color(2, 132, 199)
    pdf.cell(0, 15, nombre_usuario.upper(), ln=True, align="C")
    
    # Cos del text explicatiu
    pdf.ln(8)
    pdf.set_font("Helvetica", "", 14)
    pdf.set_text_color(60, 60, 60)
    texto_logro = (
        "Ha completat amb un exit rotund del 100% les proves del coneixement mitologic.\n"
        "Ha demostrat distingir amb criteri academic les invencions de Hollywood enfront del "
        "mite original d'Heracles, superant els enganys d'Hades i guanyant-se un lloc d'honor etern."
    )
    pdf.multi_cell(0, 10, texto_logro, align="C")
    
    # Signatures oficials
    pdf.ln(25)
    pdf.set_font("Courier", "B", 14)
    pdf.set_text_color(30, 30, 30)
    pdf.cell(130, 10, "Segell Oficial de l'Olimp", ln=False, align="C")
    pdf.cell(130, 10, "Signat: Philoctetes", ln=True, align="C")
    
    pdf.set_font("Courier", "I", 11)
    pdf.cell(130, 5, "[ Zeus Pater ]", ln=False, align="C")
    pdf.cell(130, 5, "(Entrenador d'Herois)", ln=True, align="C")

    # Guardar en memòria i servir
    pdf_output = io.BytesIO()
    pdf.output(pdf_output)
    pdf_output.seek(0)

    return send_file(
        pdf_output, 
        mimetype='application/pdf', 
        download_name='diploma_heroe_vertader.pdf', 
        as_attachment=True
    )

if __name__ == "__main__":
    app.run(debug=True)