# -*- coding: utf-8 -*-
# Traduzione IT -> EN, parte 4: catalogo, riconoscimento dei nomi, varianti di ricerca
M("const LANG='it';","const LANG='en';")
M("Costruttore: ${esc(a.maker)}","Manufacturer: ${esc(a.maker)}")
M("Già presente: <b>${esc(f.asset.name)}</b>${f.via==='alias'?' (nome alternativo)':''}. Selezionalo dal menu «Asset operativo»: ha già limiti, fonti e livello di affidabilità.",
  "Already present: <b>${esc(f.asset.name)}</b>${f.via==='alias'?' (alternative name)':''}. Select it from the “Operational asset” menu: it already has limits, sources and a reliability level.")
M("<b>Attenzione</b>: «${esc(f.sibling)}» è un velivolo diverso da «${esc(f.asset.name)}», già presente: i suoi limiti non sono trasferibili.",
  "<b>Warning</b>: “${esc(f.sibling)}” is a different aircraft from “${esc(f.asset.name)}”, which is already present: its limits cannot be transferred.")
M("Scheda tecnica, varianti del nome: ","Datasheet, name variants: ")
M(" (si aprono in una nuova scheda; poi copia i valori qui sopra).</div>"," (they open in a new tab; then copy the values above).</div>")
M("<div>Costruttore: ${lk(vs[0]+' manufacturer',`chi produce «${vs[0]}»`)}; poi cerca la scheda sul sito del costruttore.</div>",
  "<div>Manufacturer: ${lk(vs[0]+' manufacturer',`who makes “${vs[0]}”`)}; then look for the datasheet on the manufacturer’s site.</div>")
M("Già nel catalogo: «${known.asset.name}»${known.via==='alias'?' (nome alternativo)':''}. Selezionalo dal menu «Asset operativo».",
  "Already in the catalogue: “${known.asset.name}”${known.via==='alias'?' (alternative name)':''}. Select it from the “Operational asset” menu.")
M("`Esiste già come «${dup.asset.name}»${dup.via==='alias'?' (nome alternativo)':''}.`","`It already exists as “${dup.asset.name}”${dup.via==='alias'?' (alternative name)':''}.`")
M("<li><b>Catalogo</b>: i mezzi del catalogo sono ricercati con un processo fisso: varianti del nome (grafia, trattino, spazio, marchio, nome precedente) e velivoli fratelli da non confondere; costruttore; scheda tecnica e comunicati del costruttore; pagine di settore solo per confermare. Ogni limite riporta fonte e livello: A pubblicato dal costruttore, C condizione dimostrata o fonte indiretta, D generico. Dove il costruttore non pubblica un dato, il campo resta generico o vuoto.</li>",
  "<li><b>Catalogue</b>: the assets in the catalogue are researched with a fixed process: name variants (spelling, hyphen, space, trademark, former name) and sibling aircraft not to be confused; manufacturer; the manufacturer’s datasheet and press releases; sector pages only to confirm. Each limit carries its source and level: A published by the manufacturer, C demonstrated condition or indirect source, D generic. Where the manufacturer does not publish a figure, the field stays generic or empty.</li>")
M("'Leonardo (già AgustaWestland)'","'Leonardo (formerly AgustaWestland)'")
