"""Inhoud van het simulatiespel veranderrollen (casus SoundWave BV).

Bron: 'Simulatiespel veranderrollen - docenteninstructie' en '- studenten'
(Brightspace, Praktijkopdracht 5, 2026 P1N). Teksten zijn letterlijk overgenomen, behalve het profiel van
het bedrijf: SoundWave maakt hier oortjes en koptelefoons voor industrie, lucht- en ruimtevaart en defensie,
en de klant die dreigt te vertrekken is een vliegtuigbouwer in plaats van Coolblue (ADR-WK13-BEC-TUT2, B23).
Sanne knapt af op een invoering tijdens de jaarlijkse kwaliteitsaudit in plaats van de decemberperiode (B24).
TOEZEGGING_REGEL en TOEZEGGING_PAST zijn toegevoegd: de bron zegt niet wanneer en hoe toezeggingen werken (B25, B26).
lvl = kleinste set waarin de rol meedoet: 1=S, 2=M, 3=L, 4=XL, 5=Alles.
"""

SETS = [  # naam, spelers, veranderteam (toegevoegd), doelgroep (toegevoegd)
    ("S", 10, "Eva, Sophie, Theo", "Joyce, Peter, Kim, Henk, Marco, Kees, Brigitte"),
    ("M", 15, "S + Tom, Lisa", "S + Sanne, Daan, Sven"),
    ("L", 20, "M + Ahmed", "M + Ingrid, Jan, Zoe, Milan"),
    ("XL", 26, "L + Rashid, Kevin", "L + Lara, Willem, Noura, Bart"),
    ("Alles", 30, "XL + Elise", "XL + Anja, Jens, Fatima"),
]

VERANDERTEAM = [
    dict(nr=1, emo="🎯", naam="Eva", functie="algemeen directeur", rol="Sponsor", lvl=1,
         taak="Je bent de hoogste baas en geeft de aanzet tot de verandering. Je presenteert de verandering in ronde 1 (max. 2 min) en sluit af in ronde 3. Jij beslist over de toezeggingen: je mag er maximaal drie gebruiken.",
         weet="Zonder verbetering dreigt de grootste klant, een vliegtuigbouwer, orders weg te halen. Het systeem is al gekocht en gaat door; de vorm van de invoering ligt nog open.",
         letop="Je wilt graag overtuigen en zenden. Lukt het je om eerst te luisteren?"),
    dict(nr=2, emo="🌟", naam="Sophie", functie="HR-directeur (managementteam)", rol="Champion", lvl=1,
         taak="Je onderschrijft de verandering openlijk vanuit het managementteam. Je let er vooral op dat zorgen van medewerkers serieus worden genomen.",
         weet="Er zijn geen ontslagen gepland, maar dat is nog niet officieel toegezegd. Alleen de sponsor kan dat beloven.",
         letop="Je wilt aandacht voor zorgen. Merk je dat die worden weggewuifd, dan zeg je daar iets van tegen het veranderteam."),
    dict(nr=3, emo="🧭", naam="Tom", functie="engineer", rol="Regisseur", lvl=2,
         taak="Je hebt het totale veranderproces doordacht en vormgegeven, en bewaakt de structuur. Je legt uit hoe het systeem werkt.",
         weet="Registratie kost per handeling ongeveer 5 seconden. Een pilot in één team is technisch goed mogelijk.",
         letop="Je houdt van structuur en details. Verlies de mensen niet uit het oog."),
    dict(nr=4, emo="🚀", naam="Ahmed", functie="projectleider invoering", rol="Trekker", lvl=3,
         taak="Je leidt de invoering praktisch: planning, acties en voortgang. Je laat zien wat het systeem oplevert en wilt snel aan de slag.",
         weet="De eerste zes weken na de invoering verwacht je ongeveer 10% minder productie. Een tijdelijk lagere norm is haalbaar.",
         letop="Je wilt praktische voordelen zien. Pas op dat je niet over twijfels heen walst."),
    dict(nr=5, emo="🔧", naam="Lisa", functie="operator", rol="Change agent", lvl=2,
         taak="Je hebt in een demo met het systeem gewerkt en vond het prettig. Je wilt collega's helpen.",
         weet="In de demo merkte je dat het systeem fouten direct laat zien, zodat je ze meteen kunt herstellen.",
         letop="Je komt het best tot je recht als je collega's echt mag helpen, bijvoorbeeld als buddy."),
    dict(nr=6, emo="🔧", naam="Kevin", functie="operator", rol="Change agent", lvl=4,
         taak="Je bent jong en digitaal vaardig en helpt collega's op weg.",
         weet="Je kent het systeem van een vorige werkgever.",
         letop="Een negatieve sfeer raakt je. Negeert het veranderteam de weerstand, dan haak je af en zwijg je de rest van het spel."),
    dict(nr=7, emo="🔧", naam="Rashid", functie="operator", rol="Change agent", lvl=4,
         taak="Je leert snel nieuwe systemen en denkt mee over de invoering.",
         weet="Je hebt al ideeën voor handige werkinstructies.",
         letop="Je wilt erkenning voor wat je bijdraagt. Krijg je die niet, dan doe je minder moeite."),
    dict(nr=24, emo="🔧", naam="Elise", functie="trainer", rol="Change agent", lvl=5,
         taak="Je geeft straks de trainingen voor het systeem.",
         weet="Training in kleine groepen op eigen tempo is mogelijk, mits de sponsor er tijd voor vrijmaakt.",
         letop="Je wilt een echte rol in de invoering. Zorg dat je die krijgt."),
    dict(nr=28, emo="🔧", naam="Theo", functie="senior operator", rol="Change agent", lvl=1,
         taak="Je bent ervaren en gerespecteerd. Collega's luisteren naar je.",
         weet="Je zag eerdere veranderingen mislukken en snapt de twijfels, maar gelooft dat deze kan slagen.",
         letop="Je wilt erkenning voor je ervaring. Je bent het sterkst als je eerlijk bent over de risico's."),
]

# afk = kleur waarnaar de afknapper je laat zakken (None: geen pijl in de bron)
DOELGROEP = [
    dict(nr=8, naam="Joyce", functie="operator", desc="Informele leider op de vloer.", houding="Medestander", start="groen", max="groen", lvl=1,
         denkt="Als het ons echt helpt, ben ik de eerste die meedoet.",
         trekt="Blijf je 🟢 houden? Dan moet het veranderteam eerlijk zijn over wat er met de prestatiedata gebeurt.",
         afknapper="Als iets wordt verzwegen of mooier voorgesteld", afk="oranje",
         luistert="niemand; Brigitte en Kim luisteren naar jou."),
    dict(nr=9, naam="Sanne", functie="QC-medewerker", desc="Je controleert de kwaliteit.", houding="Medestander", start="groen", max="groen", lvl=2,
         denkt="Eindelijk minder fouten.",
         trekt="Blijf je 🟢 houden? Dan wil je een realistische planning voor de invoering.",
         afknapper="Invoering midden in de drukke weken van de jaarlijkse kwaliteitsaudit", afk="oranje", luistert="Lara."),
    dict(nr=10, naam="Anja", functie="logistiek medewerker", desc="Je verwerkt de goederen.", houding="Medestander", start="groen", max="groen", lvl=5,
         denkt="Klinkt goed, maar laat maar zien.",
         trekt="Concrete voorbeelden van hoe het in de praktijk werkt.",
         afknapper="Een vaag verhaal zonder voorbeelden", afk="oranje", luistert="Milan."),
    dict(nr=25, naam="Milan", functie="teamondersteuner", desc="Je helpt teams waar nodig.", houding="Medestander", start="groen", max="groen", lvl=3,
         denkt="Prima, als het maar goed georganiseerd wordt.",
         trekt="Een duidelijk stappenplan: wie doet wat en wanneer?",
         afknapper="Chaos of onduidelijkheid over wie aanspreekpunt is", afk="oranje", luistert="Tom."),
    dict(nr=29, naam="Lara", functie="QC-medewerker", desc="Je bent gericht op kwaliteit.", houding="Medestander", start="groen", max="groen", lvl=4,
         denkt="Minder retouren, daar teken ik voor.",
         trekt="Cijfers over hoeveel fouten het systeem voorkomt.",
         afknapper="Als tempo belangrijker lijkt dan kwaliteit", afk="oranje", luistert="Sanne."),
    dict(nr=11, naam="Peter", functie="shiftleader", desc="Je stuurt een team aan.", houding="Twijfelaar", start="oranje", max="groen", lvl=1,
         denkt="Wat betekent dit voor mijn rol als shiftleader?",
         trekt="Duidelijkheid over je eigen rol en het tijdpad.",
         afknapper="“Dat zien we later wel.”", afk="rood", luistert="Kees. Daan luistert naar jou."),
    dict(nr=12, naam="Jan", functie="planner", desc="Je werkt al 15 jaar met Excel.", houding="Twijfelaar", start="oranje", max="groen", lvl=3,
         denkt="Ik ben niet zo digitaal.",
         trekt="Training op je eigen tempo.",
         afknapper="“Het is heel intuïtief, dat leer je zo.”", afk="rood", luistert="Ahmed."),
    dict(nr=13, naam="Fatima", functie="monteur", desc="Je onderhoudt de machines.", houding="Twijfelaar", start="oranje", max="groen", lvl=5,
         denkt="Nóg een systeem om bij te houden?",
         trekt="Laten zien dat het systeem jou tijd bespaart, bijvoorbeeld doordat storingen sneller worden gemeld.",
         afknapper="Extra administratie", afk="rood", luistert="Tom."),
    dict(nr=14, naam="Kim", functie="operator", desc="Je werkt heel nauwkeurig.", houding="Twijfelaar", start="oranje", max="groen", lvl=1,
         denkt="Wat als ik een fout maak op die tablet en iedereen ziet het?",
         trekt="De zekerheid dat je fouten mag maken in de leerfase, bijvoorbeeld een oefenomgeving.",
         afknapper="Nadruk op prestaties per persoon", afk="rood", luistert="Joyce."),
    dict(nr=15, naam="Daan", functie="operator", desc="Je werkt in een hoog tempo en haalt altijd je norm.", houding="Twijfelaar", start="oranje", max="groen", lvl=2,
         denkt="Gaat dat getik op een tablet me niet ophouden?",
         trekt="Duidelijkheid over hoeveel tijd registreren kost en wat er met de normen gebeurt.",
         afknapper="Een hogere norm", afk="rood", luistert="Peter."),
    dict(nr=26, naam="Zoe", functie="operator", desc="Je bent net begonnen.", houding="Twijfelaar", start="oranje", max="groen", lvl=3,
         denkt="Ik ken het oude systeem nog niet eens.",
         trekt="Persoonlijke begeleiding, bijvoorbeeld een vaste buddy.",
         afknapper="“Zoek het maar uit.”", afk="rood", luistert="Theo."),
    dict(nr=30, naam="Jens", functie="magazijnmedewerker", desc="Je werkt in het magazijn.", houding="Twijfelaar", start="oranje", max="groen", lvl=5,
         denkt="Geldt dit eigenlijk ook voor ons?",
         trekt="Een duidelijk beeld van wat er voor het magazijn verandert.",
         afknapper="Tegenstrijdige antwoorden", afk="rood", luistert="Anja."),
    dict(nr=16, naam="Henk", functie="operator", desc="25 jaar in dienst, vakman. Je doet nu allerlei taken en straks de hele dienst één onderdeel.", houding="Tegenstander", start="rood", max="groen", lvl=1,
         denkt="Ik heb al drie systemen zien komen en gaan.",
         trekt="Respect voor je ervaring en invloed op je eigen werk, bijvoorbeeld zelf taken rouleren.",
         afknapper="Als je als “het probleem” wordt behandeld.", afk=None,
         luistert="niemand. Marco, Ingrid en Bart luisteren naar jou."),
    dict(nr=17, naam="Ingrid", functie="operator", desc="Je werkt al jaren op je eigen manier, met afwisseling.", houding="Tegenstander", start="rood", max="groen", lvl=3,
         denkt="Het gaat nu toch prima?",
         trekt="Bewijs dat het systeem de kwaliteit echt verbetert, en behoud van afwisseling in je werk.",
         afknapper="“Het moet nu eenmaal.”", afk=None, luistert="Henk."),
    dict(nr=18, naam="Marco", functie="operator", desc="Je bent cynisch geworden.", houding="Tegenstander", start="rood", max="oranje", lvl=1,
         denkt="Weer zo'n managementspeeltje.",
         trekt="Erkenning dat eerdere veranderingen slecht zijn verlopen.",
         afknapper="Overdreven enthousiasme of marketingpraat.", afk=None, luistert="Henk."),
    dict(nr=19, naam="Kees", functie="shiftleader", desc="Straks bepaalt het systeem de indeling van jouw team, niet jij.", houding="Tegenstander", start="rood", max="groen", lvl=1,
         denkt="Ik raak de controle over mijn team kwijt.",
         trekt="Inspraak: een plek in de werkgroep die over de invoering meebeslist.",
         afknapper="Merken dat alles al besloten is zonder jou.", afk=None,
         luistert="niemand. Peter en Sven luisteren naar jou."),
    dict(nr=20, naam="Willem", functie="operator", desc="Je bent wantrouwend tegenover management.", houding="Tegenstander", start="rood", max="groen", lvl=4,
         denkt="Wat ze niet zeggen, is het belangrijkst.",
         trekt="Alleen collega's kunnen je overtuigen. Gesprekken met het management werken niet. Zijn minstens twee operators om je heen 🟢, dan mag je een stap omhoog.",
         afknapper="Als het veranderteam je probeert te “bewerken”.", afk=None, luistert="je directe collega's."),
    dict(nr=21, naam="Brigitte", functie="operator", desc="Je bent bang je baan te verliezen.", houding="Tegenstander", start="rood", max="groen", lvl=1,
         denkt="Straks doet die computer mijn werk.",
         trekt="Zekerheid: een duidelijke toezegging over banen.",
         afknapper="Een ontwijkend antwoord over banen.", afk=None, luistert="Joyce."),
    dict(nr=22, naam="Sven", functie="operator", desc="De werkdruk is nu al hoog.", houding="Tegenstander", start="rood", max="groen", lvl=2,
         denkt="Er kan echt niks meer bij.",
         trekt="Minder werkdruk tijdens de invoering, bijvoorbeeld een tijdelijk lagere norm.",
         afknapper="“Het kost je maar een paar seconden.”", afk=None, luistert="Kees."),
    dict(nr=23, naam="Noura", functie="operator", desc="Je bent onzeker over je digitale vaardigheden.", houding="Tegenstander", start="rood", max="groen", lvl=4,
         denkt="Ik ga dit nooit snappen.",
         trekt="Training in een veilige setting, waar fouten maken mag.",
         afknapper="Voor de groep aangesproken worden op je twijfels.", afk=None, luistert="Theo."),
    dict(nr=27, naam="Bart", functie="operator", desc="Je bent praktisch ingesteld en houdt niet van verandering.", houding="Tegenstander", start="rood", max="oranje", lvl=4,
         denkt="Laat me gewoon mijn werk doen.",
         trekt="Concreet zien wat je morgen anders moet doen, liefst met een korte demo.",
         afknapper="Lange verhalen en theorie.", afk=None, luistert="Henk."),
]

HOUDING_EMO = {"Medestander": "🤝", "Twijfelaar": "❓", "Tegenstander": "⛔"}

TOEZEGGINGEN = [
    ("A", "Prestaties op teamniveau", "Op het scherm in de hal staan alleen teamprestaties, geen individuele prestaties."),
    ("B", "Eerst een pilot", "Eén vrijwillig team test het systeem vier weken. Pas daarna volgt de rest."),
    ("C", "Training en buddy", "Iedereen krijgt training op eigen tempo, en elk team krijgt een change agent als vaste buddy."),
    ("D", "Werkgroep", "Een werkgroep met medewerkers en shiftleaders beslist mee over hoe de invoering verloopt."),
    ("E", "Baangarantie", "Er vallen geen ontslagen door het nieuwe systeem."),
    ("F", "Zelf rouleren", "Teams bepalen zelf hoe ze taken rouleren. Het systeem registreert, maar deelt niet per persoon in."),
    ("G", "Lagere norm", "De eerste zes weken geldt een productienorm die 10% lager ligt."),
]

# Spelregel voor de toezeggingen, in spelinstructie en docentinstructie (B25). Niet op de rolkaarten.
TOEZEGGING_REGEL = (
    "Alleen de sponsor doet toezeggingen, met de toezeggingskaarten: in ronde 2 en 3, en maximaal drie. "
    "Ze geeft de kaart aan de persoon of groep voor wie de toezegging is; die houdt hem. "
    "Een toezegging telt als concreet en geloofwaardig. "
    "Raakt ze wat iemand over de streep trekt, dan gaat die persoon één stap omhoog. "
    "Ook dan geldt hooguit één stap per ronde. De sponsor kan een toezegging niet terugnemen.")

# Bij wie raakt een toezegging wat hen over de streep trekt? Alleen in de docentinstructie (B26).
TOEZEGGING_PAST = {
    "A": ["Kim", "Joyce"],
    "B": ["Sanne"],
    "C": ["Jan", "Zoe", "Noura"],
    "D": ["Kees"],
    "E": ["Brigitte"],
    "F": ["Henk", "Ingrid"],
    "G": ["Sven", "Daan"],
}

GEBEURTENISSEN = [
    ("1", "Resultaat bij een ander bedrijf",
     "Een vergelijkbaar bedrijf meldt: met hetzelfde systeem 35% minder fouten binnen twee maanden.",
     "wie als trigger bewijs, cijfers of voorbeelden heeft, mag één stap omhoog als het veranderteam dit actief gebruikt."),
    ("2", "Gerucht in de kantine",
     "“De prestatiedata worden straks gebruikt in de beoordelingsgesprekken.”",
     "wie een afknapper rond controle of zichtbaarheid heeft, gaat één stap omlaag, tenzij het veranderteam binnen 3 minuten overtuigend reageert."),
    ("3", "Klant dreigt te vertrekken",
     "De grootste klant, een vliegtuigbouwer, meldt: als de leveringen nog een maand te laat zijn, gaat 30% van de orders naar een concurrent.",
     "geen automatische verschuiving. Kijk hoe het veranderteam deze urgentie gebruikt."),
]

FACTOREN = [
    ("📈", "Nut", "Davis, Venkatesh", "“Wat levert het mij op?”", "laat met cijfers en voorbeelden zien wat het oplevert."),
    ("🖐️", "Gebruiksgemak", "Davis, Venkatesh", "“Kan ik dit wel?”", "demo, oefenen, training op eigen tempo."),
    ("👥", "Sociale invloed", "Venkatesh", "“Wat doen de anderen?”", "werk via informele leiders en collega's."),
    ("🧰", "Faciliterende condities", "Venkatesh", "“Krijg ik tijd en hulp?”", "buddy, training, tijd vrijmaken."),
    ("⚖️", "Macht en belangen", "Markus", "“Wat verlies ik?”", "erkennen, inspraak, onderhandelen."),
]

SPELVERLOOP = [  # fase, minuten, wat
    ("Voorbereiding", 8, "Iedereen leest zijn kaart. Het veranderteam overlegt apart over de aanpak. Het adviesteam leest de geheugensteun op kaart B en zoekt waar nodig in de syllabus (Davis, Venkatesh, Markus)."),
    ("Ronde 1: startbijeenkomst", 8, "De sponsor presenteert de verandering (max. 2 min). Daarna is er ruimte voor vragen en reacties."),
    ("Tussenmeting", 2, "Iedereen uit de doelgroep steekt tegelijk een kleur op."),
    ("Ronde 2: beïnvloeding", 15, "Gesprekken één-op-één en in kleine groepjes. Het adviesteam stuurt adviesbriefjes naar de sponsor. De sponsor kan toezeggingen doen."),
    ("Gebeurtenis", 3, "De docent brengt een gebeurtenis in. Reageer erop vanuit je rol."),
    ("Ronde 3: slotbijeenkomst", 10, "De sponsor sluit plenair af. Laatste kans om draagvlak te creëren. De sponsor kan nog toezeggingen doen."),
    ("Eindmeting", 2, "Is minimaal 70% van de doelgroep 🟢?"),
    ("Ronde 4: opstelling", 7, "Iedereen stelt zich op in het lokaal: hoe verhouden de rollen zich tot elkaar?"),
]

LESPLAN = [  # onderdeel, minuten, wat
    ("Check-in", 5, "–"),
    ("Casus het communiceren van verandering", 55, "Het simulatiespel, inclusief ronde 4: opstelling"),
    ("Reflectie op de casus", 30, "Nabespreking (zie hieronder)"),
    ("Theorie veranderrollen (herhaling)", 15, "Bouw voort op de tabel wat werkte bij wie uit de reflectie"),
    ("Implementatieplan aanscherpen", 45, "Transfer in vier stappen met het werkblad (zie hieronder)"),
]
