"""Polish display labels only. Never send these strings as SmartThings commands."""

# A course number is unique only within its appliance family and reference table.
WASHER = {
    "Table_02_Course_1B": "Bawełna",
    "Table_02_Course_1C": "Eco 40–60",
    "Table_02_Course_1D": "Super szybkie pranie",
    "Table_02_Course_1E": "Szybkie pranie 15 min",
    "Table_02_Course_1F": "Intensywne pranie na zimno",
    "Table_02_Course_20": "Higieniczna para",
    "Table_02_Course_21": "Kolory",
    "Table_02_Course_22": "Wełna",
    "Table_02_Course_23": "Odzież wierzchnia",
    "Table_02_Course_24": "Pościel",
    "Table_02_Course_25": "Syntetyki",
    "Table_02_Course_26": "Delikatne",
    "Table_02_Course_27": "Płukanie i wirowanie",
    "Table_02_Course_28": "Odpompowanie i wirowanie",
    "Table_02_Course_29": "Czyszczenie bębna+",
    "Table_02_Course_2A": "Jeansy",
    "Table_02_Course_2B": "Pranie optymalne",
    "Table_02_Course_2D": "Ciche pranie",
    "Table_02_Course_2E": "Ubrania dziecięce",
    "Table_02_Course_2F": "Odzież sportowa",
    "Table_02_Course_30": "Pochmurny dzień",
    "Table_02_Course_32": "Koszule",
    "Table_02_Course_33": "Ręczniki"
}

DRYER = {
    "Table_03_Course_16": "Bawełna",
    "Table_03_Course_17": "Super szybkie suszenie",
    "Table_03_Course_18": "Syntetyki",
    "Table_03_Course_19": "Delikatne",
    "Table_03_Course_1A": "Wełna",
    "Table_03_Course_1B": "Pościel",
    "Table_03_Course_1C": "Koszule",
    "Table_03_Course_1D": "Ręczniki",
    "Table_03_Course_1E": "Odzież wierzchnia",
    "Table_03_Course_20": "Do prasowania",
    "Table_03_Course_21": "Higiena",
    "Table_03_Course_22": "Ciche suszenie",
    "Table_03_Course_23": "Szybkie suszenie 35 min",
    "Table_03_Course_24": "Zimne powietrze",
    "Table_03_Course_25": "Ciepłe powietrze",
    "Table_03_Course_27": "Suszenie na czas",
    "Table_03_Course_29": "Suszenie AI",
    "Table_03_Course_2B": "Osuszanie bębna",
    "Table_03_Course_4C": "Odświeżanie"
}

OVEN = {
    "AirSousvide": "Sous-vide z gorącym powietrzem",
    "AirSousVide": "Sous-vide z gorącym powietrzem",
    "Autocook": "Gotowanie automatyczne",
    "AutoCook": "Gotowanie automatyczne",
    "Bake": "Pieczenie",
    "BottomHeat": "Grzanie dolne",
    "Broil": "Grillowanie",
    "ConvectionBake": "Pieczenie z termoobiegiem",
    "ConvectionBroil": "Grillowanie z termoobiegiem",
    "ConvectionRoast": "Pieczenie mięsa z termoobiegiem",
    "Dehydrate": "Suszenie żywności",
    "Deodorization": "Usuwanie zapachów",
    "Descale": "Odkamienianie",
    "Drain": "Opróżnianie zbiornika",
    "FanConventional": "Grzanie góra i dół z wentylatorem",
    "IntensiveCook": "Pieczenie intensywne",
    "MicroWave": "Mikrofale",
    "Microwave": "Mikrofale",
    "MicroWaveConvection": "Mikrofale z termoobiegiem",
    "MicroWaveGrill": "Mikrofale z grillem",
    "MicroWaveRoast": "Pieczenie z mikrofalami",
    "MultiLevelCook": "Pieczenie wielopoziomowe",
    "PlateWarm": "Podgrzewanie talerzy",
    "ProRoasting": "Pieczenie profesjonalne",
    "Proof": "Wyrastanie ciasta",
    "SteamBake": "Pieczenie z parą",
    "SteamBottomConvection": "Para, grzanie dolne i termoobieg",
    "SteamBottomHeatplusConvection": "Para, grzanie dolne i termoobieg",
    "SteamTopConvection": "Para, grzanie górne i termoobieg",
    "SteamTopHeatplusConvection": "Para, grzanie górne i termoobieg",
    "SteamClean": "Czyszczenie parowe",
    "SteamRoast": "Pieczenie mięsa z parą",
    "warming": "Podgrzewanie",
    "NoOperation": "Brak wybranego trybu",
    "Others": "Inny tryb"
}

DISHWASHER = {
    "normal": "Standardowy",
    "quick": "Szybki",
    "rinseOnly": "Samo płukanie",
    "prewash": "Płukanie wstępne",
    "heavy": "Intensywny",
    "smartAuto": "Automatyczny"
}

PHASE = {
    "idle": "Brak aktywnego etapu",
    "none": "Brak aktywnego etapu",
    "finish": "Zakończono",
    "finished": "Zakończono",
    "complete": "Zakończono",
    "completed": "Zakończono",
    "end": "Zakończono",
    "delay": "Opóźniony start",
    "delayEnd": "Opóźniony start",
    "delayedStart": "Opóźniony start",
    "pause": "Wstrzymano",
    "paused": "Wstrzymano",
    "ready": "Gotowy",
    "sensing": "Wykrywanie",
    "weightSensing": "Wykrywanie załadunku",
    "rinse": "Płukanie",
    "rinsing": "Płukanie",
    "drain": "Odpompowanie wody",
    "draining": "Odpompowanie wody",
    "dry": "Suszenie",
    "drying": "Suszenie",
    "cooling": "Chłodzenie",
    "coolDown": "Chłodzenie",
    "coolingDown": "Chłodzenie",
    "heat": "Nagrzewanie",
    "heating": "Nagrzewanie",
    "preheat": "Nagrzewanie wstępne",
    "preheating": "Nagrzewanie wstępne",
    "cooking": "Przygotowywanie potrawy",
    "cook": "Przygotowywanie potrawy",
    "cleaning": "Czyszczenie",
    "clean": "Czyszczenie",
    "keepWarm": "Podtrzymywanie ciepła",
    "warming": "Podtrzymywanie ciepła",
    "wash": "Mycie",
    "washing": "Mycie",
    "prewash": "Mycie wstępne",
    "preWash": "Mycie wstępne",
    "mainWash": "Mycie zasadnicze",
    "hotRinse": "Płukanie na gorąco",
    "coldRinse": "Płukanie na zimno",
    "rinseAid": "Nabłyszczanie",
    "autoRelease": "Otwieranie drzwi",
    "autoDoorOpen": "Otwieranie drzwi",
    "preDrain": "Wstępne odpompowanie wody",
    "defrosting": "Trwa rozmrażanie",
    "fastPreheat": "Szybkie nagrzewanie",
    "scheduledEnd": "Zaplanowane zakończenie",
    "scheduledStart": "Zaplanowany start",
    "searing": "Obsmażanie",
    "stoneHeating": "Nagrzewanie kamienia",
    "timeHoldPreheat": "Utrzymywanie temperatury po nagrzaniu",
    "sanitizing": "Dezynfekcja"
}

LAUNDRY_PHASE = {
    "wash": "Pranie",
    "washing": "Pranie",
    "mainWash": "Pranie zasadnicze",
    "prewash": "Pranie wstępne",
    "preWash": "Pranie wstępne",
    "spin": "Wirowanie",
    "spinning": "Wirowanie",
    "rinseSpin": "Płukanie i wirowanie",
    "soak": "Namaczanie",
    "soaking": "Namaczanie",
    "bubbleSoak": "Aktywna piana",
    "waterSupply": "Pobieranie wody",
    "fill": "Pobieranie wody",
    "filling": "Pobieranie wody",
    "weightDetection": "Ważenie wsadu",
    "loadSensing": "Ważenie wsadu",
    "wrinklePrevent": "Ochrona przed zagnieceniami",
    "wrinklePrevention": "Ochrona przed zagnieceniami",
    "antiCrease": "Ochrona przed zagnieceniami",
    "airWash": "Odświeżanie powietrzem",
    "steam": "Para",
    "washLoadDetect": "Wykrywanie załadunku",
    "dryingFinish": "Zakończono suszenie",
    "sensing": "Wykrywanie załadunku",
    "delayWash": "Opóźniony start prania",
    "freezeProtection": "Ochrona przed zamarzaniem",
    "aiWash": "Pranie AI",
    "aiRinse": "Płukanie AI",
    "aiSpin": "Wirowanie AI",
    "aiDrying": "Suszenie AI",
    "continuousDehumidifying": "Osuszanie ciągłe",
    "dehumidifying": "Osuszanie",
    "internalCare": "Czyszczenie wnętrza",
    "refreshing": "Odświeżanie",
    "thawingFrozenInside": "Rozmrażanie wnętrza"
}

MODE_STATE = {
    "run": "W trakcie",
    "running": "W trakcie",
    "pause": "Wstrzymano",
    "paused": "Wstrzymano",
    "stop": "Zatrzymano",
    "stopped": "Zatrzymano",
    "ready": "Gotowy",
    "finish": "Zakończono",
    "finished": "Zakończono",
    "complete": "Zakończono",
    "idle": "Bezczynny",
    "active": "Aktywny",
    "on": "Włączone",
    "off": "Wyłączone",
    "online": "Online",
    "ONLINE": "Online",
    "offline": "Offline",
    "OFFLINE": "Offline",
    "playing": "Odtwarzanie",
    "play": "Odtwarzanie",
    "buffering": "Buforowanie",
    "powerOff": "Wyłączone"
}

PLAYBACK = {
    "playing": "Odtwarzanie",
    "play": "Odtwarzanie",
    "stopped": "Zatrzymano",
    "stop": "Zatrzymano",
    "paused": "Wstrzymano",
    "pause": "Wstrzymano",
    "buffering": "Buforowanie",
    "rewind": "Przewijanie wstecz",
    "rewinding": "Przewijanie wstecz",
    "fastForward": "Przewijanie do przodu",
    "fastForwarding": "Przewijanie do przodu",
    "idle": "Bezczynny"
}

DRY_LEVEL = {
    "none": "Bez suszenia",
    "damp": "Wilgotne",
    "less": "Mniej suche",
    "normal": "Normalny",
    "more": "Bardziej suche",
    "very": "Bardzo suche"
}

WATER_TEMP = {
    "none": "Brak ustawienia",
    "cold": "Zimna woda",
    "hot": "Gorąca woda",
    "warm": "Ciepła woda",
    "ecoWarm": "Ciepła woda Eco",
    "15": "15 °C",
    "20": "20 °C",
    "30": "30 °C",
    "40": "40 °C",
    "50": "50 °C",
    "60": "60 °C",
    "70": "70 °C",
    "80": "80 °C",
    "90": "90 °C",
    "95": "95 °C"
}

SPIN = {
    "none": "Brak ustawienia",
    "rinseHold": "Zatrzymanie wody po płukaniu",
    "noSpin": "Bez wirowania",
    "low": "Niskie obroty",
    "medium": "Średnie obroty",
    "high": "Wysokie obroty",
    "extraHigh": "Bardzo wysokie obroty",
    "100": "100 obr./min",
    "200": "200 obr./min",
    "300": "300 obr./min",
    "400": "400 obr./min",
    "500": "500 obr./min",
    "600": "600 obr./min",
    "700": "700 obr./min",
    "800": "800 obr./min",
    "900": "900 obr./min",
    "1000": "1000 obr./min",
    "1100": "1100 obr./min",
    "1200": "1200 obr./min",
    "1300": "1300 obr./min",
    "1400": "1400 obr./min",
    "1500": "1500 obr./min",
    "1600": "1600 obr./min",
    "1700": "1700 obr./min",
    "1800": "1800 obr./min",
    "1900": "1900 obr./min",
    "2000": "2000 obr./min"
}

_PROGRAMS = {"washer": WASHER, "dryer": DRYER, "oven": OVEN, "dishwasher": DISHWASHER}
_STATES = {"water_temp": WATER_TEMP, "rpm": SPIN, "dry_level": DRY_LEVEL,
           "mode": MODE_STATE, "playback": PLAYBACK}


def value_label(profile, field, raw):
    """Match exact vendor states. Unknown programs retain their original code."""
    if field == "program":
        return _PROGRAMS.get(profile, {}).get(raw)
    if field == "phase":
        if profile in ("washer", "dryer") and raw in LAUNDRY_PHASE:
            return LAUNDRY_PHASE[raw]
        return PHASE.get(raw)
    if field == "mode" and profile == "light" and raw == "online":
        return "Dostępny"
    return _STATES.get(field, {}).get(raw)
