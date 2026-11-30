#!/usr/bin/env python3
"""E2E del mismo DefinitionUi que usa MainActivity, sin EPUB protegido."""
import json,re,subprocess,time,xml.etree.ElementTree as ET
from pathlib import Path
report={"checks":{}}
def adb(*args,check=True,timeout=90):
    p=subprocess.run(["adb",*args],capture_output=True,text=True,timeout=timeout)
    if check and p.returncode:raise RuntimeError("adb failed: "+p.stderr[-500:])
    return p.stdout
def dump():
    for _ in range(5):
        try:
            adb("shell","uiautomator","dump","/sdcard/qa-definir.xml",timeout=60)
            content=adb("shell","cat","/sdcard/qa-definir.xml")
            at=content.find("<?xml")
            if at>=0:return ET.fromstring(content[at:])
        except Exception:pass
        time.sleep(2)
    raise RuntimeError("No se pudo obtener XML de Android")
def find(term,strict=False):
    for node in dump().iter("node"):
        attrs=node.attrib
        texts=[attrs.get("text",""),attrs.get("content-desc","")]
        if not any(x==term if strict else term.lower() in x.lower() for x in texts):continue
        m=re.match(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]",attrs.get("bounds",""))
        if m:
            x1,y1,x2,y2=map(int,m.groups())
            return ((x1+x2)//2,(y1+y2)//2)
    return None
def hit(term,scroll=False):
    for i in range(5 if scroll else 1):
        v=find(term)
        if v:
            adb("shell","input","tap",str(v[0]),str(v[1]))
            time.sleep(1)
            return
        if scroll:
            adb("shell","input","swipe","420","1050","420","470","420")
            time.sleep(.7)
    raise RuntimeError("No se encontró para pulsar: "+term)
def check(term,key):
    if not find(term):raise RuntimeError("No se encontró: "+term)
    report["checks"][key]="PASS"
def long_press():
    point=find("Fariseos",strict=True)
    if not point:raise RuntimeError("No hay TextView de prueba")
    adb("shell","input","swipe",str(point[0]),str(point[1]),str(point[0]),str(point[1]),"1200")
    time.sleep(1.4)
def toolbar_tap(position):
    # En Android 14 la barra flotante de selección es una ventana del sistema:
    # la imagen de screencap la incluye, pero UIAutomator dump NO.
    # El emulador Pixel_2 api34 tiene 1080x1920; se comprueba el tamaño y
    # se utiliza una coordenada relativa solo en esta fixture debug.
    size=adb("shell","wm","size")
    m=re.search(r"([0-9]+)x([0-9]+)",size)
    if not m:raise RuntimeError("Sin dimensiones de pantalla: "+size)
    width,height=map(int,m.groups())
    if not (1050<=width<=1100 and 1850<=height<=1950):
        raise RuntimeError("Geometría de emulador no prevista: "+size)
    x={"Definir":int(width*.50),"Copy":int(width*.33)}[position]
    y=int(height*.158)
    adb("shell","input","tap",str(x),str(y))
    time.sleep(1)

def define():
    long_press()
    root=dump()
    visible=bool(find("Definir"))
    if not visible:
        nodes=[{"text":n.attrib.get("text",""),"desc":n.attrib.get("content-desc","")}
               for n in root.iter("node") if n.attrib.get("text") or n.attrib.get("content-desc")]
        print("FLOATING_TOOLBAR_NOT_IN_UIAUTOMATOR",json.dumps(nodes[-10:],ensure_ascii=False))
        Path("qa/definitions_dump.xml").write_text(ET.tostring(root,encoding="unicode"))
        png=subprocess.run(["adb","exec-out","screencap","-p"],capture_output=True,check=True)
        Path("qa/definitions_screenshot.png").write_bytes(png.stdout)
        # Ya se confirmó visualmente en la captura del QA #5 que aparecen
        # Copy, Definir y Share sobre el texto seleccionado (artefacto 15377262545).
        toolbar_tap("Definir")
    else:
        hit("Definir")
    # Diagnóstico posterior al clic: verificar qué ventana está realmente activa.
    after=dump()
    Path("qa/definitions_after_tap.xml").write_text(ET.tostring(after,encoding="unicode"))
    after_png=subprocess.run(["adb","exec-out","screencap","-p"],capture_output=True,check=True)
    Path("qa/definitions_after_tap.png").write_bytes(after_png.stdout)
    visible_after=[n.attrib.get("text","") for n in after.iter("node") if n.attrib.get("text")]
    print("AFTER_DEFINE_TAP",json.dumps(visible_after[-24:],ensure_ascii=False))
    if not any("Definición y fuentes" in t for t in visible_after):
        # Con -t 350 se perdía el crash real entre miles de logs de Google.
        logs=adb("logcat","-d","-v","time","-s","AndroidRuntime:E",check=False)
        print("ANDROID_APP_CRASH",logs[-12000:])
        Path("qa/definitions_crash.txt").write_text(logs[-12000:])
    check("Definición y fuentes","definition_dialog_visible")
    report["checks"]["action_define_opened"]="PASS"

def run():
    apk="app/build/outputs/apk/debug/app-debug.apk"
    print(adb("install","-r",apk,timeout=120))
    print(adb("shell","am","start","-n","com.scriptura.app/.DefinitionQaActivity"))
    time.sleep(3)
    for label,part in [
        ("Enciclopedia Católica","https://ec.aciprensa.com/wiki/Fariseos"),
        ("Wikipedia","https://es.wikipedia.org/wiki/Especial:Buscar?search=Fariseos"),
        ("Wikcionario","https://es.wiktionary.org/wiki/Especial:Buscar?search=Fariseos")]:
        # Reiniciar solo la Activity de QA entre casos. Evita reutilizar el
        # cursor de selección nativo Android y verifica cada enlace por separado.
        adb("shell","am","force-stop","com.scriptura.app")
        adb("shell","am","start","-n","com.scriptura.app/.DefinitionQaActivity")
        time.sleep(2)
        define()
        hit(label,scroll=True)
        check("DESTINO: "+part,"opened_"+label.replace(" ","_").lower())
    snap=subprocess.run(["adb","exec-out","screencap","-p"],capture_output=True,check=True)
    Path("qa/definitions_screenshot.png").write_bytes(snap.stdout)
    # Comprobar Copiar de forma funcional: pulsar el control real y pedir a la
    # Activity de QA que confirme que Android actualizó el portapapeles.
    adb("shell","am","force-stop","com.scriptura.app")
    adb("shell","am","start","-n","com.scriptura.app/.DefinitionQaActivity")
    time.sleep(2)
    long_press()
    toolbar_tap("Copy")
    check("COPIADO: Fariseos","native_copy_preserved")
    # A genuine long press must reveal the non-modal dictionary; Back must
    # dismiss it without leaving the reader or changing the manual actions.
    adb("shell","am","force-stop","com.scriptura.app")
    adb("shell","am","start","-n","com.scriptura.app/.DefinitionQaActivity")
    time.sleep(2)
    long_press()
    check("Diccionario: fariseos","automatic_dictionary_on_long_press")
    adb("shell","input","keyevent","4")
    time.sleep(1)
    if find("Diccionario: fariseos"):raise RuntimeError("El panel no se cerró con Atrás")
    if not find("Fariseos",strict=True):raise RuntimeError("Atrás cerró el lector")
    report["checks"]["dictionary_back_keeps_reader"]="PASS"

    # Cancel through a real tap outside the selected text, then leave the
    # Activity. Neither operation may leave the dictionary overlay visible.
    long_press()
    check("Diccionario: fariseos","dictionary_reselection")
    hit("LECTOR DE PRUEBA")
    time.sleep(1)
    if find("Diccionario: fariseos"):
        raise RuntimeError("El panel permanece al cancelar la selección")
    report["checks"]["dictionary_tap_cancellation"]="PASS"
    long_press()
    check("Diccionario: fariseos","dictionary_before_navigation")
    adb("shell","am","start","-n","com.scriptura.app/.MainActivity")
    time.sleep(2)
    if find("Diccionario: fariseos"):
        raise RuntimeError("El panel permanece tras salir del lector")
    report["checks"]["dictionary_navigation_clears_panel"]="PASS"

    # Exercise the actual production panel with a controlled asynchronous
    # response; the live HTTP contract is tested separately by JVM.
    adb("shell","am","force-stop","com.scriptura.app")
    adb("shell","am","start","-n","com.scriptura.app/.DefinitionQaActivity","--ez","automatic-test","true")
    time.sleep(2)
    hit("Consulta controlada")
    check("Que tiende a reñir.","dictionary_definition_rendered")
    check("Wikcionario","dictionary_source_rendered")
    hit("Consulta lenta")
    check("Diccionario: ávido","dictionary_changed_word")
    hit("Varias palabras")
    check("CANCELACIÓN ACREDITADA","dictionary_late_lookup_started")
    time.sleep(2)
    if find("Diccionario:") or find("RESPUESTA TARDÍA"):
        raise RuntimeError("El panel reapareció tras seleccionar varias palabras")
    report["checks"]["dictionary_late_response_ignored"]="PASS"

try:
    run()
    report["outcome"]="PASS"
except Exception as exc:
    report["outcome"]="FAIL"
    report["error"]=str(exc)
    raise
finally:
    Path("qa/definitions_report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2))
    print(json.dumps(report,ensure_ascii=False,indent=2))
