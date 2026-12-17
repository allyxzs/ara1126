
# ARA 1126 Breathing Guide — plain-language techniques, local only.
TECHNIQUES={
 "calm":{"name":{"en":"Long exhale","pt":"Expiração longa","es":"Exhalación larga"},"pattern":[4,2,6],
  "steps":{"en":["Sit comfortably and drop your shoulders.","Breathe in through your nose for 4 counts.","Pause gently for 2 counts — no forcing.","Breathe out slowly for 6 counts, like cooling a hot drink.","Repeat; if dizzy, return to normal breathing."],
           "pt":["Sente-se confortável e solte os ombros.","Inspire pelo nariz contando até 4.","Pause com suavidade por 2 tempos — sem forçar.","Expire devagar contando até 6, como esfriando uma bebida quente.","Repita; se der tontura, volte a respirar normalmente."],
           "es":["Siéntate cómodo y suelta los hombros.","Inhala por la nariz contando hasta 4.","Pausa con suavidad 2 tiempos — sin forzar.","Exhala despacio contando hasta 6, como enfriando una bebida caliente.","Repite; si hay mareo, vuelve a respirar normal."]}},
 "focus":{"name":{"en":"Box breathing","pt":"Respiração quadrada","es":"Respiración cuadrada"},"pattern":[4,4,4],
  "steps":{"en":["Sit tall, feet on the floor.","Inhale 4, hold 4, exhale 4, hold 4 (the fourth side).","Keep the counts even and quiet.","If holding feels hard, shorten to 3 counts."],
           "pt":["Sente-se ereto, pés no chão.","Inspire 4, segure 4, expire 4, segure 4 (o quarto lado).","Mantenha as contagens iguais e silenciosas.","Se segurar for difícil, reduza para 3 tempos."],
           "es":["Siéntate erguido, pies en el suelo.","Inhala 4, retén 4, exhala 4, retén 4 (el cuarto lado).","Mantén las cuentas iguales y silenciosas.","Si retener cuesta, reduce a 3 tiempos."]}},
 "sleep":{"name":{"en":"4-7-8 wind-down","pt":"Desaceleração 4-7-8","es":"Desaceleración 4-7-8"},"pattern":[4,7,8],
  "steps":{"en":["Lie down and relax your jaw.","Inhale quietly for 4.","Hold for 7 — only if comfortable.","Exhale slowly for 8.","Do at most 4 cycles; stop if uncomfortable."],
           "pt":["Deite-se e relaxe a mandíbula.","Inspire em silêncio contando até 4.","Segure por 7 — só se for confortável.","Expire devagar contando até 8.","Faça no máximo 4 ciclos; pare se incomodar."],
           "es":["Acuéstate y relaja la mandíbula.","Inhala en silencio contando hasta 4.","Retén 7 — solo si es cómodo.","Exhala despacio contando hasta 8.","Haz como máximo 4 ciclos; para si incomoda."]}},
 "gentle":{"name":{"en":"Natural breathing","pt":"Respiração natural","es":"Respiración natural"},"pattern":[3,0,3],
  "steps":{"en":["Breathe as you normally do — do not force depth.","Notice the air at your nose for 3 counts in, 3 out.","Let your belly move a little.","Rest whenever you like."],
           "pt":["Respire como de costume — não force a profundidade.","Perceba o ar no nariz: 3 tempos entrando, 3 saindo.","Deixe a barriga se mover um pouco.","Descanse quando quiser."],
           "es":["Respira como siempre — no fuerces la profundidad.","Nota el aire en la nariz: 3 tiempos entrando, 3 saliendo.","Deja que el abdomen se mueva un poco.","Descansa cuando quieras."]}},
}
SAFETY={"en":"Stop if you feel dizzy, tingly or short of breath. Shortness of breath or chest pain needs urgent medical care.",
"pt":"Pare se sentir tontura, formigamento ou falta de ar. Falta de ar ou dor no peito exige atendimento urgente.",
"es":"Para si sientes mareo, hormigueo o falta de aire. La falta de aire o el dolor en el pecho exige atención urgente."}
def guide(goal="calm",minutes=5,experience="beginner",lang="en"):
    if goal not in TECHNIQUES: raise ValueError("goal must be calm|focus|sleep|gentle")
    if lang not in ("en","pt","es"): raise ValueError("lang must be en|pt|es")
    if experience not in ("beginner","regular"): raise ValueError("experience must be beginner|regular")
    minutes=float(minutes)
    if not 1<=minutes<=30: raise ValueError("minutes out of range 1-30")
    t=TECHNIQUES[goal]; pat=list(t["pattern"])
    if experience=="beginner" and pat[1]>4: pat[1]=4  # gentler hold for beginners
    cycle=sum(pat)+(pat[1] if goal=="focus" else 0)
    cycles=max(1,int(minutes*60//cycle))
    if goal=="sleep": cycles=min(cycles,4)
    return {"goal":goal,"technique":t["name"][lang],"pattern":"-".join(map(str,pat)),
            "cycleSeconds":cycle,"cycles":cycles,"plannedMinutes":round(cycles*cycle/60,2),
            "steps":t["steps"][lang],"safety":SAFETY[lang],"lang":lang}
def demo(lang="en"):
    g=guide("calm",5,"regular",lang)
    head={"en":"4-2-6 · 25 cycles in 5 min","pt":"4-2-6 · 25 ciclos em 5 min","es":"4-2-6 · 25 ciclos en 5 min"}[lang]
    return {"agente":"ara1126","referencia":"2026-12-17","ficticio":True,"headline":head,**g}
def grafico():
    bars=""
    for i,(goal,col) in enumerate([("calm","#60a5fa"),("focus","#e0f2fe"),("sleep","#2563eb"),("gentle","#93c5fd")]):
        cyc=sum(TECHNIQUES[goal]["pattern"]); h=cyc*11
        bars+=f'<rect x="{70+i*140}" y="{300-h}" width="82" height="{h}" rx="10" fill="{col}"/><text x="{111+i*140}" y="330" text-anchor="middle" fill="#e2e8f0" font-family="sans-serif" font-size="17">{goal} {cyc}s</text>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="370" viewBox="0 0 640 370"><rect width="640" height="370" rx="20" fill="#050d1f"/><text x="36" y="48" fill="#f1f5f9" font-family="sans-serif" font-size="24" font-weight="bold">ARA 1126 · cycle seconds by goal</text>{bars}</svg>\n'
