from datetime import datetime,timezone
from html import escape
import json,time,re
from controls import FAMILIES, MODE
from labels import value_label
from pathlib import Path
from features import selectable
from protocol import VERSION
from account import connected, received, summary_ready

def registry():
    path=Path("/share/st_companion_entities.json")
    try:
        if path.is_symlink() or path.stat().st_size>4194304: return {}
        data=json.loads(path.read_text())
        if isinstance(data,dict):
            return {k:v for k,v in data.items() if isinstance(v,dict)}
    except (OSError,ValueError):
        pass
    return {}

def picker(state,key,ids,form):
    chosen=set(state.get("entities",{}).get(key,[]))
    allowed=selectable(state,key)
    rows={r[0]:r[1:] for r in state.get("attributes",{}).get(key,[])}
    for name in chosen: rows.setdefault(name,["",None,None])
    body=form.replace("<form ", '<form class="picker" ')+f"""
    <input type="hidden" name="target" value="{key}">
    <input type="hidden" name="action" value="entities">
    <input type="hidden" name="revision" value="{state.get('revision',0)}">
    <p>Wybierz dodatkowe sensory. Odznaczenie wyłącza ich publikację. Podstawowe encje pozostają aktywne.</p>
    <ha-input class="query" type="search" placeholder="Szukaj atrybutu, wartości lub encji" aria-label="Filtr"></ha-input>
    <div class="tools"><ha-switch class="empty">Ukryj puste</ha-switch><ha-switch class="only">Wybrane</ha-switch>
    <ha-button type="button" data-mark="yes" appearance="plain">Zaznacz widoczne</ha-button>
    <ha-button type="button" data-mark="no" appearance="plain">Odznacz widoczne</ha-button></div>
    <div class="table"><table><thead><tr><th>HA</th><th>Atrybut i encja</th><th>Wartość</th><th>Aktualizacja</th></tr></thead><tbody>"""
    for name,(value,unit,ts) in sorted(rows.items()):
        check=f'<ha-checkbox name="attr" aria-label="{esc(name)}" value="{esc(name)}" {"checked" if name in chosen else ""}></ha-checkbox>' if name in allowed or name in chosen else "—"
        eid=ids.get(name,"Oczekuje na HA") if name in chosen else ""
        body+=f'<tr data-empty="{int(value=="")}"><td>{check}</td><td data-raw>{esc(name)}<small data-attribute="{esc(name)}">{esc(eid)}</small></td><td data-raw>{esc(value if value not in ("",None) else "—")} {esc(unit or "")}</td><td><time>{esc(ts or "—")}</time></td></tr>'
    body+='</tbody></table></div><div class="tools"><ha-button type="submit" variant="brand" appearance="accent">Zapisz encje</ha-button><output></output></div></form>'
    return body

from features import DEFAULTS,LIMITS
from diagnostics import summary as timing_summary, COMMAND_LIMIT, READ_LIMIT

def esc(value):
    return escape(str(value))

from profiles import normalized,profile
NAMES={
    "mode": "Stan pracy",
    "phase": "Etap programu",
    "end": "Przewidywane zakończenie",
    "progress": "Postęp według urządzenia",
    "remaining": "Szacowany czas do końca",
    "program": "Wybrany program",
    "illuminance": "Natężenie oświetlenia",
    "brightness": "Jasność względna",
    "detected": "Wykryto dźwięk",
    "listening": "Funkcja wykrywania dźwięku",
    "door": "Drzwi",
    "auto_open": "Automatyczne otwieranie po cyklu",
    "child_lock": "Blokada rodzicielska",
    "lamp": "Stan oświetlenia",
    "microwave": "Ustawiona moc mikrofal",
    "temperature": "Temperatura w komorze",
    "target": "Temperatura zadana",
    "volume": "Głośność",
    "power": "Zasilanie",
    "remote": "Zezwolenie na zdalne sterowanie",
    "source": "Źródło",
    "mute": "Wyciszenie",
    "playback": "Odtwarzanie",
    "sound": "Poziom ciśnienia akustycznego",
    "watts": "Pobór mocy",
    "humidity": "Wilgotność względna",
    "channel": "Kanał",
    "rpm": "Prędkość wirowania",
    "rinses": "Liczba płukań",
    "dry_level": "Poziom suszenia",
    "water_temp": "Temperatura wody"
}
PROFILE_NAMES={
    ("light","mode"):"Dostępność pomiaru",
    ("audio","mode"):"Stan detekcji dźwięku",
    ("audio","power"):"Zasilanie czujnika",
}

def reading_name(kind,key):
    return PROFILE_NAMES.get((kind,key),NAMES.get(key,key))

TYPES=FAMILIES
RESULTS={"rechecking":"Ponowny odczyt po rozbieżności","superseded":"Zastąpiono nowszym ustawieniem","denied":"Samsung odmówił wykonania","sent":"Wysłano · oczekiwanie na odczyt","matched":"Stan zgodny","different":"Stan różni się od oczekiwanego","unknown":"Brak potwierdzenia stanu","authorization":"Odmowa dostępu","cli_error":"Błąd CLI","unconfirmed":"Brak potwierdzenia wysyłki","timeout":"Przekroczono czas","429":"Limit Samsunga"}
DOMAINS={"switch":"Przełącznik","select":"Lista wyboru","button":"Przycisk","number":"Wartość liczbowa","light":"Światło","media_player":"Odtwarzacz"}

def icon(k,slot="start"):
    return f'<ha-svg-icon slot="{slot}" data-icon="{esc(k)}" aria-hidden="true"></ha-svg-icon>'

def row(heading,sub="",value="",glyph="",href=""):
    """Slot content is escaped at the call site."""
    tag="ha-list-item-button" if href else "ha-list-item-base"
    link=f' href="{esc(href)}"' if href else ""
    body=icon(glyph) if glyph else ""
    body+=f'<span slot="headline">{heading}</span>'
    if sub:body+=f'<span slot="supporting-text">{sub}</span>'
    if value:body+=f'<span slot="end" class="reading">{value}</span>'
    if href:body+=icon("next","end")
    return f'<{tag} wrap-headline wrap-supporting-text{link}>{body}</{tag}>'

def card(header,body,actions=""):
    footer=f'<div class="card-actions">{actions}</div>' if actions else ""
    return f'<ha-card outlined header="{header}">{body}{footer}</ha-card>'

def device_link(ids):
    device=ids.get("@device","")
    if not re.fullmatch("[0-9a-f]{32}",device):return ""
    return f'<ha-button appearance="plain" variant="brand" target="_top" href="/config/devices/device/{device}">Otwórz w Home Assistant</ha-button>'

def controls_card(item,ids):
    rows=item.get("controls",{})
    content=""
    if not rows:
        content='<div class="card-content">Urządzenie udostępnia tylko odczyty.</div>'
    for part in ("main","cavity-01"):
        group=[(k,v) for k,v in rows.items() if v["part"]==part]
        if not group:continue
        if part!="main":content+='<h3>Druga komora</h3>'
        content+='<ha-list-base>'
        for k,v in group:
            eid=ids.get("@"+k,"Oczekiwanie na rejestr HA")
            tip=esc(v.get("blocked") or "")
            result=v.get("value")
            kind=esc(DOMAINS[v["domain"]])
            if v.get("options"):kind+=f' ({len(v["options"])})'
            value=kind
            if result is not None and not isinstance(result,dict):
                value=display("program" if v["domain"]=="select" else "",result,item.get("profile"))+" "+esc(v.get("unit") or "")
            sub=esc(eid)+(" · "+kind if value!=kind else "")+("<br>"+tip if tip else "")
            content+=row(esc(v["label"]),sub,value,v["domain"])
        content+='</ha-list-base>'
    if "microwave" in item.get("parts",{}).get("main",{}) and "main.microwave" not in rows:
        content+='<div class="card-content">Moc mikrofal dostępna tylko do odczytu. Urządzenie nie podało dozwolonych wartości.</div>'
    return card("Sterowanie w Home Assistant",content,device_link(ids))

def duration(ms):
    return "—" if ms is None else f"{int(ms)} ms"


def diagnostics(state):
    now=time.time()
    read=state.get("last_read")
    text='<ha-list-base>'
    if read:
        sub=f'{stamp(read["time"])} · Liczba urządzeń {int(read["count"])}'
        text+=row("Ostatni odczyt CLI",sub,duration(read["duration"]),"cloud")
    else:
        text+=row("Ostatni odczyt CLI","Brak danych",glyph="cloud")
    delivery=state.get("delivery")
    if received(state,now):
        text+=row("Ostatnie potwierdzenie HA",stamp(delivery[0]),duration(delivery[1]),"devices")
    else:
        text+=row("Brak potwierdzenia HA",stamp(delivery[0]) if delivery else "",glyph="devices")
    text+='</ha-list-base><p>HA potwierdza też odbiór danych z pamięci dodatku.</p>'
    return card("Synchronizacja",text)


def measurements(state):
    reads,commands=timing_summary(state,time.time())
    def metric(name,scope,values,icon_name):
        count,total,ms=values
        return row(name,f"{count} / {total} · {scope}",duration(ms),icon_name)
    text='<ha-list-base class="columns st-metrics">'
    text+=metric("Udane odczyty CLI",f"24 h · maks. {READ_LIMIT} prób",reads,"cloud")
    text+=metric("Potwierdzone polecenia",f"7 dni · maks. {COMMAND_LIMIT} prób",commands,"commands")
    text+='</ha-list-base><p>Czas od przyjęcia polecenia do odczytu zgodnego stanu.</p>'
    return card("Mediana czasu odpowiedzi",text)


def timing_line(entry):
    labels=(("queue","Kolejka"),("send","Wysyłka CLI"),("wait","Oczekiwanie"),
            ("read","Odczyt CLI"),("total","Razem w dodatku"))
    values=entry.get("timing",{})
    items=[(label,duration(values[k])) for k,label in labels if k in values]
    if "delay_ms" in entry:
        items.append(("Planowana przerwa",duration(entry["delay_ms"])))
    if "reads" in entry:
        items.append(("Liczba odczytów",str(int(entry["reads"]))))
    return '<div class="st-times">'+''.join(f'<span>{label} {val}</span>' for label,val in items)+'</div>'


def history(state):
    rows=state.get("history",[])
    text=""
    legacy=[]
    for r in rows:
        label=r.get("label") or r["command"]
        if "target" in r:
            label="Włącz światło" if r["target"] else "Wyłącz światło"
        elif label.startswith("Uruchom ·"):
            label="Uruchom"
        component=r["component"]
        sub=stamp(r["time"])+" · "+esc(r["origin"])
        if component!="main":
            sub+=" · "+("Druga komora" if component=="cavity-01" else esc(component))
        result=esc(RESULTS.get(r["result"],r["result"]))
        if "ref" not in r:
            legacy.append(row(esc(r["device"])+" · "+esc(label),sub,result))
            continue
        total=r.get("timing",{}).get("total")
        elapsed=duration(total) if total is not None and r["result"]!="rechecking" else ""
        text+=f'<details class="st-command" data-entry="{esc(r["ref"])}"><summary>'
        text+=f'<span><span data-device-title translate="no">{esc(r["device"])}</span> · {esc(label)}<small>{sub}</small></span>'
        text+=f'<span class="st-result">{result}<small>{elapsed}</small></span></summary>'
        text+=timing_line(r)+'</details>'
    if not text:
        text='<div class="card-content">Brak poleceń</div>'
    if legacy:
        text+='<details class="st-legacy" data-entry="legacy"><summary>Starsze zdarzenia poza statystyką</summary><ha-list-base>'+"".join(legacy)+'</ha-list-base></details>'
    return card("Ostatnie polecenia",text)

UNITS={"temperature":"°C","target":"°C","illuminance":"lx","microwave":"W","sound":"dB","progress":"%","volume":"%","remaining":"min","watts":"W","humidity":"%"}
PL={"on":"Włączone","off":"Wyłączone","ready":"Gotowy","stop":"Zatrzymano","run":"W trakcie","running":"W trakcie","active":"Aktywny","idle":"Bezczynny","paused":"Wstrzymano","pause":"Wstrzymano","detected":"Wykryto dźwięk","noSound":"Nie wykryto dźwięku","disabled":"Detekcja wyłączona","eco":"Eco","unknown":"Brak odczytu","online":"Online","muted":"Wyciszony","unmuted":"Dźwięk włączony","wash":"Mycie","dry":"Suszenie","rinse":"Płukanie","finish":"Zakończono"}

def attribute_unit(count):
    if count==1:return "atrybut"
    if 2<=count%10<=4 and not 12<=count%100<=14:return "atrybuty"
    return "atrybutów"

def title(meta):
    return esc(meta["name"])

def stamp(value):
    if not value:return "—"
    if isinstance(value,(int,float)):value=datetime.fromtimestamp(value,timezone.utc).isoformat()
    return f'<time class="clock">{esc(value)}</time>'

def display(k,v,kind=None):
    if v is None or v=="":return "—"
    if k=="end":return stamp(v)
    label=value_label(kind,k,str(v))
    if label is not None:return esc(label)
    if k=="program":return esc(MODE.get(str(v),v))
    if k in ("source","channel"):return '<span translate="no">'+esc(v)+'</span>'
    if k=="remote":return "Dozwolone" if v else "Niedozwolone"
    if isinstance(v,bool):
        return {"detected":("Nie wykryto dźwięku","Wykryto dźwięk"),"door":("Zamknięte","Otwarte"),"child_lock":("Odblokowana","Zablokowana")}.get(k,("Wyłączone","Włączone"))[v]
    return esc(PL.get(str(v),v))+(" "+UNITS[k] if k in UNITS else "")

def summary(item):
    if item.get("offline"):return "Offline"
    if not item.get("seen"):return "Oczekiwanie na odczyt"
    if time.time()>item.get("next",0)+120:return "Dane nieaktualne"
    p=item.get("parts",{}).get("main",{})
    if item["profile"]=="light":return display("illuminance",p.get("illuminance"))
    if item["profile"]=="audio":return display("mode",p.get("mode"))
    if p.get("power")=="off":return "Wyłączone"
    keys=["mode","program","temperature","remaining"] if item["profile"] not in ("tv","soundbar") else ["power","source","volume"]
    return " · ".join(display(k,p[k],item["profile"]) for k in keys if p.get(k) is not None and (k!="remaining" or p[k])) or display("mode",p.get("mode"))

def panel(state,opts,status,busy,csrf,auth,preview,notice,route=''):
    opts={**DEFAULTS,**opts}
    form=f'<form method="post"><input type="hidden" name="version" value="{state.get("revision",0)}"><input type="hidden" name="csrf" value="{csrf}">'
    step = state.get("setup_step", 0) if route in ("", "setup") else 0
    if step:
        form += f'<input type="hidden" name="wizard" value="{step}">'
    def action(code,label,key="",extra="",style=""):
        return f'{form}<input type="hidden" name="target" value="{key}">{extra}<input type="hidden" name="action" value="{code}"><ha-button type="submit" variant="{"danger" if style=="send" else "brand"}" appearance="{"accent" if style else "plain"}">{icon("refresh") if code=="refresh" else ""}{esc(label)}</ha-button></form>'
    count=state.get("calls",0)
    budget=opts["daily_budget"]
    selected=state["selected"]
    catalog=state["catalog"]
    status_text={"signed_out":"Wylogowano","ok":"Połączono","ready":"Oczekiwanie na odczyt","cli_error":"Błąd CLI","internal":"Błąd przetwarzania","timeout":"Przekroczono czas oczekiwania","reading":"Pobieranie","login":"Logowanie","budget":"Limit dzienny","authorization":"Wymagane logowanie","queued":"W kolejce","429":"Przerwa po limicie","sending":"Wysyłanie"}.get(status,status)
    tab,_,key=route.partition(".")
    if key not in selected:key=""
    tabs=[("","Urządzenia"),("selection","Wybór urządzeń"),("settings","Ustawienia"),("health","Diagnostyka")]
    if key:tabs=[("device."+key,"Przegląd"),("attributes."+key,"Atrybuty"),("commands."+key,"Sterowanie")]
    nav=""
    for k,text in tabs:
        glyph={"":"devices","selection":"selection","health":"health","settings":"settings",
               "device":"devices","attributes":"attributes","commands":"commands"}[k.partition(".")[0]]
        active="aria-current=page" if k==route else ""
        nav += (f'<a href="?view={k}" aria-label="{text}" {active}>'
                f'<ha-tab name="{text}" {"active" if active else ""}>'
                f'<ha-svg-icon slot="icon" data-icon="{glyph}"></ha-svg-icon></ha-tab></a>')
    heading=('<ha-icon-button href="./" label="Urządzenia" data-icon="back"></ha-icon-button>'
             +'<span data-device-title translate="no">'+title(catalog[key])+'</span>') if key else ""
    result=f"""<!doctype html><html lang="pl"><head><meta charset="utf-8"><title>ST Companion</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="./ui.css"><script defer src="./ui.js"></script></head>
<body><header><h1>{heading}</h1><nav aria-label="ST Companion">{nav}</nav></header><main>"""
    if step:
        title_step = ("Konto Samsung", "Wybór urządzeń", "Synchronizacja",
                      "Parowanie z Home Assistant", "Podsumowanie")[step-1]
        result += (f'<section class="setup"><div class="steps"><img src="./icon.png" alt="" width="44" height="44">'
                   f'<div><small>Krok {step} / 5</small><h2>{title_step}</h2></div></div>'
                   f'<wa-progress-bar value="{step*20}" aria-label="Postęp konfiguracji"></wa-progress-bar>')
        tab = {2: "selection", 3: "settings", 4: "settings"}.get(step, "setup")
    if auth:
        attempt = f'<input type="hidden" name="attempt" value="{auth[2]}">'
        if notice:
            result += f'<ha-alert alert-type="warning">{esc(notice)}</ha-alert>'
        return result + f"""<ha-card outlined class="login" data-until="{auth[3]}">
          <ha-button variant="brand" appearance="accent" target="_blank" rel="noopener noreferrer" href="{esc(auth[1])}">Zaloguj się do Samsunga</ha-button>
          <p>Po zatwierdzeniu skopiuj pełny adres z paska przeglądarki. Zaczyna się od <b translate="no">http://localhost:{auth[0]}/finish</b>. Komunikat o braku połączenia jest spodziewany.</p>
          <p>Wklej adres tylko tutaj. Pozostały czas <time id="login-time"></time></p>
          {action("finish","Dokończ logowanie",extra=attempt+'<ha-input type="password" name="url" label="Adres powrotu" autocomplete="off" required></ha-input>',style="main")}
          {action("cancel_login","Anuluj",extra=attempt)}</ha-card></main></body></html>"""
    if busy:
        result+='<wa-progress-bar id="busy" aria-label="Trwa odczyt" indeterminate></wa-progress-bar>'
        if not state["catalog"] or tab=="commands" and not preview:
            return result+'<ha-alert role="status">Oczekiwanie na odpowiedź SmartThings…</ha-alert>'
    if notice: result+=f'<ha-alert role="status">{esc(notice)}</ha-alert>'
    if preview and preview["key"] in selected and time.time()<preview["expires"]:
        key=preview["key"]
        result+=f'<ha-card class="note confirm"><h2 class="card-header">Potwierdź polecenie · <span data-device-title translate="no">{esc(catalog[key]["name"])}</span></h2><pre>{esc(json.dumps(preview["cmd"],ensure_ascii=False,indent=2))}</pre>To polecenie może zmienić stan urządzenia. Potwierdzenie jest ważne przez minutę.'
        result+=action("send","Wyślij polecenie",preview["nonce"],style="send")+action("cancel","Anuluj")+"</ha-card>"
        return result
    if state.get("after",0)>time.time():
        result+=f'<ha-alert alert-type="warning">Przerwa do {stamp(state["after"])}</ha-alert>'
    linked = connected(state) and bool(catalog)
    if not step and state.get("setup_step"):
        result += '<ha-button appearance="plain" href="?view=setup">Wznów konfigurację</ha-button>'
    if not step and status in ("authorization", "signed_out") and tab != "settings":
        result += action("login","Zaloguj ponownie",style="main")
    if step:
        if step > 1:
            result += '<div class="setup-nav">' + action("back","Wstecz") + '</div>'
        if step == 1:
            intro = ('<p>Połącz konto, aby pobrać listę urządzeń SmartThings. Hasło wpisujesz wyłącznie na stronie Samsunga.</p>'
                     if not linked else '<p>Sesja jest zapisana. Możesz użyć bieżącej listy urządzeń.</p>')
            choices = action("login","Zaloguj ponownie" if linked else "Połącz konto Samsung",style="" if linked else "main")
            if linked:
                choices += action("next","Dalej",style="main")
            result += card("SmartThings",intro,choices)
            result += '<ha-select id="language" label="Język panelu"></ha-select>'
        if step == 5:
            done = summary_ready(state, time.time())
            info = (row("SmartThings", value="Połączono" if linked else "Wymagane logowanie", glyph="cloud")
                    + row("Wybrane urządzenia", value=str(len(selected)), glyph="devices")
                    + row("Ostatnia udana operacja", value=stamp(state.get("last_ok")))
                    + row("Home Assistant", value="Połączono" if received(state,time.time()) else "Brak potwierdzenia"))
            choices = action("complete","Zakończ",style="main") if done else action("refresh","Odśwież wszystko","all",style="main")
            result += card("Konfiguracja zakończona" if done else "Oczekiwanie na dane",
                           '<ha-list-base>'+info+'</ha-list-base>',choices)
        if step in (1,5):
            if linked:
                result += action("leave","Zamknij kreator")
            return result + "</section></main></body></html>"
    if tab == "logout":
        note = "<p>Usuniesz lokalną sesję Samsunga. Odczyty i sterowanie zostaną wstrzymane. Wybór urządzeń i parowanie z HA pozostaną zapisane.</p>"
        return result + card("Wylogować z dodatku?", note,
            '<ha-button href="?view=settings" appearance="plain">Anuluj</ha-button>' +
            action("logout","Wyloguj",extra='<input type="hidden" name="confirm" value="local">',style="send")) + "</main></body></html>"
    if key:
        meta=catalog[key]
        item=normalized(state,key)
        ids=registry().get(key,{})
        if tab=="attributes":
            return result+'<ha-card><h2 class="card-header">Atrybuty SmartThings</h2>'+picker(state,key,ids,form)+'</ha-card>'
        if tab!="commands":
            info='<ha-list-base>'+row('<span data-device-title translate="no">'+title(meta)+'</span>',esc(TYPES[item["profile"]])+" · "+esc(meta.get("type",""))+" · "+esc(key[-6:]),"",item["profile"])
            info+=row("Stan",value=summary(item))+row("Ostatni odczyt",value=stamp(item.get("seen")))+row("Kolejny odczyt",value=stamp(item.get("next")))+'</ha-list-base>'
            name=card("Informacje o urządzeniu",info,action("refresh","Odśwież",key))
            links='<ha-list-nav aria-label="Encje">'
            links+=row("Sterowanie","",str(len(item.get("controls",{}))),"commands","?view=commands."+key)
            links+=row("Dodatkowe encje","",str(len(state.get("entities",{}).get(key,[]))),"attributes","?view=attributes."+key)
            links=card("Home Assistant",links+"</ha-list-nav>",device_link(ids))
            parts=[]
            for part,vals in item.get("parts",{}).items():
                lines="".join(row(esc(reading_name(item["profile"],k)),esc(ids.get("#"+part+"."+k,"")),display(k,v,item["profile"]),k) for k,v in vals.items())
                parts.append(card("Czujniki" if part=="main" else "Druga komora",'<ha-list-base>'+lines+'</ha-list-base>'))
            if not parts:parts=[card("Czujniki",'<div class="card-content">Brak bieżących odczytów urządzenia.</div>')]
            return result+'<div class="columns" data-live><div>'+name+links+'</div>'+"".join(parts)+'</div></main></body></html>'
        result+=controls_card(item,ids)
        options=""
        known=""
        preferred={"switch":"Zasilanie","audioMute":"Wyciszenie","audioVolume":"Głośność","mediaInputSource":"Źródło","mediaPlayback":"Odtwarzanie","ovenOperatingState":"Praca piekarnika","dishwasherOperatingState":"Praca zmywarki","soundDetection":"Detekcja dźwięku"}
        for index,(part,cap,version) in sorted(enumerate(meta.get("caps",[])),key=lambda c:(c[1][1] not in preferred,c[1][1])):
            titlecap=esc((preferred[cap]+" · " if cap in preferred else "")+part+" · "+cap)
            options+=f'<option value="{index}">{titlecap}</option>'
            definitions=state.get("definitions",{}).get(f"{cap}:{version}")
            if definitions is None:continue
            entries=""
            for name,spec in definitions.items():
                if spec.get("sensitive"):continue
                params=spec.get("arguments") or []
                fields=f'<input type="hidden" name="idx" value="{index}"><input type="hidden" name="cmd" value="{esc(name)}">'
                fields+=f'<input type="hidden" name="count" value="{len(params)}">'
                if any(param.get("schema",{}).get("type") not in ("boolean","string","integer","number") for param in params):
                    entries+=f'<p>{esc(name)} · polecenie złożone poza zakresem formularza</p>'
                    continue
                for i,param in enumerate(params):
                    schema=param["schema"]
                    typ=schema["type"]
                    choices=schema.get("enum") or ([True,False] if typ=="boolean" else [])
                    required="" if param.get("optional") else "required"
                    param_label=esc(param.get("name") or f"Parametr {i+1}")
                    if typ=="string":fields+=f'<input type="hidden" name="string{i}" value="1">'
                    if choices:
                        fields+=f'<select aria-label="{param_label}" name="arg{i}" {required}><option value="">Wybierz</option>'+''.join(f'<option value="{esc(x if typ=="string" else json.dumps(x))}">{esc(x)}</option>' for x in choices)+'</select>'
                    else:
                        limits=" ".join(f'{a}="{esc(schema[b])}"' for a,b in (("min","minimum"),("max","maximum"),("maxlength","maxLength")) if b in schema)
                        fields+=f'<ha-input label="{param_label}" name="arg{i}" type="{"text" if typ=="string" else "number"}" step="{"any" if typ=="number" else "1"}" {required} {limits}></ha-input>'

                entries+=action("preview","Podgląd · "+name,key,fields)
            known+=f'<ha-card><h2 class="card-header">{titlecap}</h2>'+(entries or "<p>Brak poleceń w definicji.</p>")+'</ha-card>'
        return result+f'<ha-expansion-panel outlined {"expanded" if known else ""} header="Zaawansowane polecenia SmartThings"><ha-card><h2 class="card-header">Funkcje urządzenia</h2><p>Pobranie definicji zużywa jedno wywołanie CLI. Wysłanie polecenia wymaga potwierdzenia.</p>'+(action("describe","Pobierz polecenia",key,'<select aria-label="Funkcja" name="idx">'+options+'</select>') if options else "<p>Brak zgłoszonych funkcji.</p>")+'</ha-card>'+known+'</ha-expansion-panel>'
    if tab=="selection":
        search='<ha-input id="search" type="search" placeholder="Szukaj urządzenia" aria-label="Szukaj urządzenia">'+icon("search")+'</ha-input>'
        rows=""
        for k,m in sorted(catalog.items(), key=lambda pair:title(pair[1]).casefold()):
            kind=profile(m)
            label=title(m)
            sub=f'<span slot="description">{esc(TYPES[kind])}</span>' if label.casefold()!=TYPES[kind].casefold() else ""
            rows+=f'<ha-settings-row wrap-heading class="device">{icon(kind,"prefix")}<span slot="heading" data-device-title translate="no">{label}</span>{sub}<ha-switch name="id" translate="no" aria-label="{label}" value="{k}" {"checked" if k in selected else ""}></ha-switch></ha-settings-row>'
        intro='<div class="card-content">Wybierz urządzenia do monitorowania. Po wyłączeniu urządzenia jego encje staną się niedostępne.</div>'
        if catalog:
            intro+=f'<div class="filter">{search}</div>'+form+rows+'<div class="card-actions"><input type="hidden" name="action" value="save"><ha-button type="submit" variant="brand" appearance="accent">Zapisz wybór</ha-button></div></form>'
        result+=card("SmartThings" if step else "Wybór urządzeń",intro,action("scan","Pobierz listę urządzeń"))
    elif tab=="settings":
        labels={
            "idle_minutes":"W spoczynku", "on_seconds":"Włączone bez programu",
            "active_seconds":"Podczas programu", "final_seconds":"Ostatnie 5 minut",
            "sensor_minutes":"Czujniki TV i huby", "offline_minutes":"Urządzenia offline",
            "backoff_minutes":"Przerwa po błędzie HTTP 429", "daily_budget":"Dzienny limit wywołań CLI",
        }
        def setting(k):
            unit="min" if k.endswith("_minutes") else "s" if k.endswith("_seconds") else ""
            lo,hi=LIMITS[k]
            cap=f' max="{hi}"' if hi is not None else ""
            hint="Wszystkie wywołania. Reset o północy UTC." if k=="daily_budget" else ""
            sub=f'<span slot="description">{hint}</span>' if hint else ""
            return f'<ha-settings-row wrap-heading><span slot="heading">{labels[k]}</span>{sub}<ha-input accessible-label="{labels[k]}" type="number" input-suffix="{unit}" required name="{k}" value="{opts[k]}" min="{lo}"{cap} step="1"></ha-input></ha-settings-row>'
        fields=[setting(k) for k in labels]
        if not step:
            account_status = ("Wylogowano" if state.get("signed_out") else "Wymagane logowanie"
                              if not linked else "Połączono" if status=="ok" else "Sesja zapisana")
            account = '<ha-list-base>' + row("SmartThings","Ostatnia udana operacja "+stamp(state.get("last_ok")),account_status,"cloud") + '</ha-list-base>'
            choices = action("login","Zaloguj ponownie" if linked else "Połącz konto Samsung",style="main")
            if not state.get("signed_out") and catalog:
                choices = '<ha-button href="?view=logout" appearance="plain">Wyloguj</ha-button>' + choices
            result += card("Konto Samsung", account, choices)
        if step != 3:
            paired = received(state, time.time())
            pair_status = "Połączono" if paired else "Brak potwierdzenia"
            pair_info = row("ST Companion",value=pair_status,glyph="devices") if not step else ""
            pair_action = "Wygeneruj kod"
            if not paired:
                pair_info += """<div class="card-content"><p>W integracji ST Companion wybierz „Połącz automatycznie”.</p>
                <a target="_blank" rel="noopener noreferrer" href="/config/integrations">Otwórz integracje</a> ·
                <a target="_blank" rel="noopener noreferrer" href="https://github.com/andrzejmarek/ha-st-companion-integration#installation">Jak zainstalować integrację?</a></div>"""
            pairing_card=card("Home Assistant", pair_info + """
          <div id="pair-result" class="card-content" hidden>
          <p>Wpisz kod w integracji ST Companion w ciągu 5 minut.</p>
          <input readonly translate="no" aria-label="Kod parowania" autocomplete="off" spellcheck="false">
          <ha-button type="button" appearance="plain" id="pair-copy">Kopiuj kod</ha-button></div>
          <div role="status" id="pair-message"></div>""",
          f'<ha-button type="button" id="pair-create" data-csrf="{csrf}" appearance="outlined">{pair_action}</ha-button>')
            if step == 4:
                result += ('<ha-alert alert-type="success">Home Assistant odbiera dane.</ha-alert>' if paired else
                           '')
                if not paired:
                    result += pairing_card
                result += action("next","Dalej" if paired else "Sprawdź połączenie",style="main")
                return result + "</section></main></body></html>"
            result += pairing_card
        if not step:
            result+=card("Panel",'<ha-settings-row wrap-heading><span slot="heading">Język</span><ha-select id="language" aria-label="Język panelu"></ha-select></ha-settings-row>',action("setup_start","Uruchom kreator konfiguracji"))
        result+=form+'<input type="hidden" name="action" value="settings">'
        result+=card("Częstotliwość odczytów",'<div class="card-content">Przy niskim limicie urządzenia w spoczynku są odpytywane rzadziej.</div>'+"".join(fields[:6]))
        result+=card("Limity i ponowne próby","".join(fields[6:]),'<ha-button type="submit" variant="brand" appearance="accent">Zapisz zmiany</ha-button>')
        result+='</form>'+action("defaults","Przywróć domyślne")
    elif tab=="health":
        connection='<ha-list-base>'+row("SmartThings",f'Ostatnia udana operacja {stamp(state.get("last_ok"))}',esc(status_text),"cloud")
        connection+=row("Wywołania CLI dzisiaj","Reset o północy UTC",f'{count} / {budget}',"health")+'</ha-list-base>'
        connection+=f'<div class="meter"><wa-progress-bar aria-label="Wykorzystany limit" value="{min(100,100*count/budget)}"></wa-progress-bar></div>'
        connection+=row("Błędy HTTP 429","Od instalacji",str(state.get("quota",0)),"cloud")
        connection+='<p>Jedno wywołanie CLI może wysłać kilka żądań do Samsunga.</p>'
        result+='<div data-live><div class="columns health">'+card("Połączenie",connection)+diagnostics(state)+'</div>'
        result+=measurements(state)+history(state)+f'<p class="st-version">ST Companion {VERSION} · CLI 3.0.1</p></div>'
    else:
        intro=f'<ha-settings-row wrap-heading><img src="./icon.png" slot="prefix" alt="" width="44" height="44"><span slot="heading">ST Companion</span><span slot="description">{esc(status_text)} · Ostatnia udana operacja {stamp(state.get("last_ok"))}</span>'
        intro+=(action("refresh","Odśwież wszystko","all") if selected else "")+'</ha-settings-row>'
        result+='<div data-live><ha-card outlined class="account">'+intro+'</ha-card>'
        devices='<ha-list-nav aria-label="Urządzenia">'
        for k in sorted(selected,key=lambda k:({"dishwasher":0,"oven":1,"washer":2,"dryer":3,"tv":4,"soundbar":5}.get(profile(catalog[k]),6),catalog[k]["name"])):
            item=normalized(state,k)
            attrs=len(state.get("attributes",{}).get(k,[]))
            devices+=row('<span data-device-title translate="no">'+title(catalog[k])+'</span>',f'Odczyt {stamp(item.get("seen"))} · <span title="Atrybuty · {attrs}">{attrs} {attribute_unit(attrs)}</span>',summary(item),item["profile"],"?view=device."+k)
        if not selected:devices+=row("Wybierz urządzenia do monitorowania",glyph="selection",href="?view=selection")
        result+=card(f'Urządzenia ({len(selected)})',devices+'</ha-list-nav>','<ha-button href="?view=selection" appearance="plain" variant="brand">Zarządzaj urządzeniami</ha-button>')+'</div>'
    return result+("</section>" if step else "")+"</main></body></html>"
