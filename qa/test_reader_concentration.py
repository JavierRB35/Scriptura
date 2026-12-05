#!/usr/bin/env python3
"""Exercise the production Library reader with real Android touch input."""
import json,re,time
from pathlib import Path
from capture_ui import adb,start,dump,candidates,hit

report={"checks":{},"limitations":["El EPUB bíblico privado y la apertura de marcas guardadas requieren aceptación física adicional."]}
def require(value,key):
    if not value: raise AssertionError(key)
    report["checks"][key]="PASS"
def chrome():
    return bool(list(candidates(dump(),"Abrir ajustes",True)))
def point():
    for _ in range(5):
        for node in dump().iter("node"):
            a=node.attrib
            if (a.get("class")!="android.widget.TextView" or
                a.get("long-clickable")!="true" or len(a.get("text",""))<25):
                continue
            m=re.fullmatch(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]",a.get("bounds",""))
            if not m: continue
            x1,y1,x2,y2=map(int,m.groups())
            if x2-x1>100 and y2-y1>35:
                return x1+(x2-x1)//3,y1+(y2-y1)//2
        adb("shell","input","swipe","420","1200","420","600","400")
        time.sleep(.8)
    raise RuntimeError("No visible selectable reader paragraph")
def tap():
    x,y=point()
    adb("shell","input","tap",str(x),str(y))
    time.sleep(.8)
def swipe():
    x,y=point()
    target=y-300 if y>500 else y+300
    adb("shell","input","swipe",str(x),str(y),str(x),str(target),"420")
    time.sleep(.8)
def run():
    start()
    hit("Abrir sección Biblioteca")
    hit("Abrir obra",scroll=True)
    hit("Leer la obra completa")
    require(chrome(),"normal_chrome_visible")
    tap()
    require(not chrome(),"short_tap_enters_concentration")
    swipe()
    require(not chrome(),"scroll_keeps_concentration")
    tap()
    require(chrome(),"second_tap_restores_chrome")
    swipe()
    require(chrome(),"scroll_does_not_enter_concentration")
    x,y=point()
    adb("shell","input","swipe",str(x),str(y),str(x),str(y),"1100")
    time.sleep(1.3)
    require(chrome(),"long_press_does_not_enter_concentration")
    # Deselect via a real tap; this action must not toggle the reading mode.
    tap()
    require(chrome(),"selection_dismissal_does_not_toggle")
    tap()
    require(not chrome(),"tap_after_deselection_enters_concentration")
    adb("shell","input","keyevent","4")
    time.sleep(.8)
    require(chrome(),"back_restores_chrome_without_leaving_reader")
    point()
    require(True,"reader_still_present")
try:
    run()
    report["outcome"]="PASS"
except Exception as error:
    report["outcome"]="FAIL"
    report["error"]=str(error)
    raise
finally:
    Path("qa/reader_concentration_report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2))
    print(json.dumps(report,ensure_ascii=False,indent=2))
