import os, pathlib
D = pathlib.Path('/home/nedadmin/sites/mk-v16')
(D/'assets').mkdir(exist_ok=True)

CSS = r"""
:root{
  --navy:#0A1F37; --navy-deep:#071628; --paper:#F7F8F9; --white:#fff;
  --silver:#AEB8C4; --ink:#0F1C2B; --muted:#5C6F84; --line:#DDE3E9;
  --accent:#9FC4E8;
  --fs-13:13px; --fs-15:15px; --fs-16:16px; --fs-18:18px; --fs-24:24px; --fs-28:28px;
  --fs-h1:clamp(34px,4.4vw,54px);
  --wrap:1240px; --gutter:clamp(20px,5vw,56px); --section:clamp(56px,7vw,104px);
  --light:100deg;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:92px}
body{margin:0;background:var(--navy);color:#fff;font:400 var(--fs-16)/1.6 Archivo,system-ui,sans-serif;
  -webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility;overflow-x:hidden}
img{display:block;max-width:100%}
a{color:inherit}
h1,h2,h3,h4{margin:0;font-weight:500;letter-spacing:-.028em;line-height:1.06}
h1{font-size:var(--fs-h1)}
h2{font-size:var(--fs-28);letter-spacing:-.02em}
h3{font-size:var(--fs-18);line-height:1.25}
h4{font-size:var(--fs-16);line-height:1.3}
p{margin:0}
.wrap{width:min(100% - 2*var(--gutter),var(--wrap));margin-inline:auto}
.mono{font-family:"JetBrains Mono",ui-monospace,monospace;font-size:var(--fs-13);letter-spacing:.05em;
  text-transform:uppercase;color:var(--silver)}
.edge{height:1px;border:0;margin:0;background:linear-gradient(var(--light),
  rgba(255,255,255,0) 0%,rgba(255,255,255,.10) 16%,rgba(255,255,255,.5) 50%,
  rgba(255,255,255,.10) 84%,rgba(255,255,255,0) 100%)}
.edge--dark{background:linear-gradient(var(--light),
  rgba(15,28,43,0) 0%,rgba(15,28,43,.08) 16%,rgba(15,28,43,.26) 50%,rgba(15,28,43,.08) 84%,rgba(15,28,43,0) 100%)}
.glass{background:rgb(255 255 255 / .06);backdrop-filter:blur(14px) saturate(1.1);
  -webkit-backdrop-filter:blur(14px) saturate(1.1);border:1px solid rgb(255 255 255 / .14)}

/* chrome — idêntico em todas as páginas */
header{position:sticky;top:0;z-index:60;background:rgb(10 31 55 / .86);
  backdrop-filter:blur(12px) saturate(1.05);-webkit-backdrop-filter:blur(12px) saturate(1.05)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:20px;height:76px}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none}
.mk{height:30px;width:auto;display:block;flex:none}
.brandtx{display:grid;gap:3px;line-height:1}
.brandtx b{font-weight:500;font-size:14px;letter-spacing:.02em}
.brandtx span{font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--silver)}
nav{display:flex;gap:26px}
nav a{font-size:var(--fs-15);color:rgb(255 255 255 / .74);text-decoration:none;padding:8px 0;
  border-bottom:1px solid transparent;transition:color .2s,border-color .2s}
nav a:hover,nav a:focus-visible{color:#fff;border-color:rgb(255 255 255 / .5)}
nav a[aria-current="page"]{color:#fff;border-color:var(--accent)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:48px;padding:0 22px;
  border-radius:2px;font-size:var(--fs-15);font-weight:500;text-decoration:none;cursor:pointer;
  border:1px solid rgb(255 255 255 / .3);background:rgb(255 255 255 / .08);color:#fff;
  transition:background .2s,border-color .2s}
.btn:hover{background:rgb(255 255 255 / .16);border-color:rgb(255 255 255 / .55)}
.btn--solid{background:#fff;color:var(--navy);border-color:#fff}
.btn--solid:hover{background:#EDF1F5;border-color:#EDF1F5}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
.skip{position:absolute;left:-9999px}
.skip:focus{left:16px;top:16px;z-index:99;background:#fff;color:var(--navy);padding:10px 16px}
.menu-btn{display:none}

/* cabeçalho de página — mesma estrutura em todas */
.page-hd{padding-block:clamp(40px,6vw,72px) clamp(24px,3vw,40px)}
.page-hd .mono{display:block;margin-bottom:16px}
.page-hd h1{max-width:22ch}
.page-hd p{max-width:52ch;color:var(--silver);margin-top:18px;font-size:var(--fs-18);line-height:1.5}

/* seções */
section{padding-block:var(--section)}
.s-paper{background:var(--paper);color:var(--ink)}
.s-paper .mono{color:var(--muted)}
.s-paper p{color:var(--muted)}
.s-head{display:grid;grid-template-columns:1fr 1fr;gap:clamp(20px,4vw,56px);align-items:end;
  margin-bottom:clamp(28px,4vw,48px)}
.s-head p{color:var(--silver);max-width:46ch}
.s-paper .s-head p{color:var(--muted)}

/* hero (só home) */
.hero{position:relative;min-height:min(86svh,720px);display:flex;align-items:flex-end;
  padding-bottom:clamp(40px,5vw,64px);isolation:isolate;overflow:hidden}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2;
  filter:saturate(.96) contrast(1.06) brightness(.72)}
.hero::after{content:"";position:absolute;inset:0;z-index:-1;
  background:linear-gradient(180deg,rgba(7,22,40,.74) 0%,rgba(7,22,40,.26) 40%,rgba(7,22,40,.88) 100%)}
.hero__in{width:min(100% - 2*var(--gutter),var(--wrap));margin-inline:auto}
.kicker{display:inline-flex;align-items:center;gap:10px;font-size:var(--fs-13);letter-spacing:.14em;
  text-transform:uppercase;color:rgb(255 255 255 / .74);margin-bottom:20px}
.kicker::before{content:"";width:32px;height:1px;background:linear-gradient(var(--light),transparent,rgba(255,255,255,.85),transparent)}
.hero h1{max-width:17ch;margin-bottom:20px}
.hero p{max-width:44ch;color:rgb(255 255 255 / .86);font-size:var(--fs-18);line-height:1.5}
.hero__act{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}
.strip{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;margin-top:clamp(32px,4vw,48px);
  background:rgb(255 255 255 / .14)}
.strip div{background:rgb(7 22 40 / .6);padding:16px 18px}
.strip b{display:block;font-size:var(--fs-18);font-weight:500}
.strip span{font-size:var(--fs-13);color:var(--silver)}

/* faixa de fotos */
.band{padding:0}
.band__row{display:grid;grid-template-columns:1.6fr 1fr 1fr;gap:1px;background:rgb(255 255 255 / .14)}
.band figure{margin:0;position:relative;overflow:hidden;background:var(--navy-deep);aspect-ratio:3/4}
.band figure:first-child{aspect-ratio:16/9}
.band img{width:100%;height:100%;object-fit:cover;filter:saturate(.95) contrast(1.05);transition:transform .6s}
.band figure:hover img{transform:scale(1.03)}
.band figcaption{position:absolute;left:0;right:0;bottom:0;padding:12px 14px;font-size:var(--fs-13);
  color:rgb(255 255 255 / .9);background:linear-gradient(transparent,rgba(7,22,40,.9))}

/* lista editorial (sistemas / ficha) */
.rows{border-top:1px solid rgb(255 255 255 / .12)}
.rows a,.rows .row{display:grid;grid-template-columns:56px 1.1fr 1.4fr auto;gap:clamp(12px,2vw,28px);
  align-items:center;padding:20px 4px;text-decoration:none;border-bottom:1px solid rgb(255 255 255 / .12);
  transition:background .2s,padding-left .2s}
.rows a:hover{background:rgb(255 255 255 / .04);padding-left:12px}
.rows .n{font-family:"JetBrains Mono",monospace;font-size:var(--fs-13);color:var(--silver)}
.rows p{font-size:var(--fs-15);color:var(--silver);max-width:56ch}
.rows .arw{color:var(--silver)}
.s-paper .rows,.s-paper .rows a,.s-paper .rows .row{border-color:var(--line)}
.s-paper .rows a:hover{background:rgba(15,28,43,.03)}
.s-paper .rows .n,.s-paper .rows p,.s-paper .rows .arw{color:var(--muted)}

/* cards técnicos */
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(14px,2vw,22px)}
.card{border:1px solid var(--line);background:#fff;padding:clamp(20px,2.4vw,28px);display:grid;gap:10px;
  align-content:start}
.card h3{color:var(--ink)}
.card p{color:var(--muted);font-size:var(--fs-15)}
.card .mono{color:var(--muted)}
.card--dark{border-color:rgb(255 255 255 / .14);background:rgb(255 255 255 / .04)}
.card--dark h3{color:#fff}
.card--dark p{color:var(--silver)}

/* foto + ficha */
.split{display:grid;grid-template-columns:1.3fr .7fr;gap:clamp(20px,4vw,44px);align-items:start}
.ph{position:relative;overflow:hidden;background:var(--navy-deep);aspect-ratio:4/3}
.ph img{width:100%;height:100%;object-fit:cover;filter:saturate(.96) contrast(1.05)}
.ph .tag{position:absolute;top:14px;left:14px;padding:7px 11px;font-size:var(--fs-13);color:#fff;
  background:rgb(7 22 40 / .6);border:1px solid rgb(255 255 255 / .2);backdrop-filter:blur(10px)}
dl.spec{margin:0;display:grid}
dl.spec div{display:grid;grid-template-columns:1fr auto;gap:16px;padding:13px 0;
  border-top:1px solid rgb(255 255 255 / .12)}
dl.spec dt{font-size:var(--fs-13);letter-spacing:.06em;text-transform:uppercase;color:var(--silver)}
dl.spec dd{margin:0;text-align:right;font-size:var(--fs-15)}
.s-paper dl.spec div{border-color:var(--line)}
.s-paper dl.spec dt{color:var(--muted)}

/* acústica: tabela de composição, sem número inventado */
.tbl{width:100%;border-collapse:collapse;font-size:var(--fs-15)}
.tbl caption{text-align:left;font-size:var(--fs-13);color:var(--muted);padding-bottom:12px}
.tbl th,.tbl td{text-align:left;padding:14px 12px;border-bottom:1px solid var(--line);vertical-align:top}
.tbl th{font-size:var(--fs-13);letter-spacing:.06em;text-transform:uppercase;color:var(--muted);font-weight:400}
.tbl td b{font-weight:500;color:var(--ink)}
.tbl .rw{font-family:"JetBrains Mono",monospace;white-space:nowrap;color:var(--ink)}
.note{margin-top:16px;font-size:var(--fs-13);color:var(--muted);max-width:70ch}

/* orçamento */
.quote{display:grid;grid-template-columns:.9fr 1.1fr;gap:clamp(24px,4vw,56px);align-items:start}
.steps{display:grid;gap:22px}
.step{display:grid;grid-template-columns:auto 1fr;gap:14px;align-items:start}
.step i{width:28px;height:28px;border:1px solid rgb(255 255 255 / .3);display:grid;place-items:center;
  font-style:normal;font-size:var(--fs-13);font-family:"JetBrains Mono",monospace;color:var(--silver)}
.step h4{margin-bottom:4px}
.step p{font-size:var(--fs-15);color:var(--silver)}
form{display:grid;gap:14px}
label{display:grid;gap:6px;font-size:var(--fs-13);letter-spacing:.06em;text-transform:uppercase;color:var(--silver)}
input,select,textarea{font:inherit;font-size:var(--fs-16);color:#fff;background:rgb(255 255 255 / .06);
  border:1px solid rgb(255 255 255 / .18);border-radius:2px;padding:12px 14px;min-height:48px}
input:focus,select:focus,textarea:focus{outline:none;border-color:rgb(255 255 255 / .55);background:rgb(255 255 255 / .1)}
textarea{min-height:92px;resize:vertical}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.hint{font-size:var(--fs-13);color:var(--silver)}

/* CTA final — igual em todas */
.cta{background:var(--navy-deep);border-top:1px solid rgb(255 255 255 / .1)}
.cta__in{display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap}
.cta h2{max-width:24ch}
.cta p{color:var(--silver);margin-top:10px;max-width:44ch}

/* rodapé */
footer{padding-block:clamp(36px,5vw,64px);background:#050F1D}
.foot{display:grid;grid-template-columns:1.5fr 1fr 1fr;gap:32px;align-items:start}
.foot p,.foot a{color:var(--silver);font-size:var(--fs-15);text-decoration:none}
.foot a:hover{color:#fff}
.foot h4{font-size:var(--fs-13);letter-spacing:.12em;text-transform:uppercase;color:rgb(255 255 255 / .55);
  margin-bottom:14px;font-weight:400}
.foot ul{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.legal{margin-top:36px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;
  font-size:var(--fs-13);color:rgb(255 255 255 / .45)}

@media (max-width:900px){
  nav{display:none}
  .s-head,.split,.quote,.foot,.grid3{grid-template-columns:1fr}
  .band__row{grid-template-columns:1fr 1fr}
  .band figure,.band figure:first-child{aspect-ratio:4/3}
  .rows a,.rows .row{grid-template-columns:36px 1fr;row-gap:6px}
  .rows p{grid-column:1/-1}
  .rows .arw{display:none}
  .strip{grid-template-columns:1fr}
  .tbl th:nth-child(3),.tbl td:nth-child(3){display:none}
}
@media (max-width:560px){
  .row2{grid-template-columns:1fr}
  .brandtx span{display:none}
  .mk{height:26px}
  .hero{min-height:76svh}
  .hero h1{max-width:100%}
  .cta__in{display:grid}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
"""

LOGO = ('<svg class="mk" viewBox="78 86 308 144" role="img" aria-label="MK Consultoria">'
 '<defs><linearGradient id="kg" x1="0" y1="0" x2="1" y2="1">'
 '<stop offset="0" stop-color="#F2F4F6"/><stop offset=".55" stop-color="#A9AEB6"/>'
 '<stop offset="1" stop-color="#7A7F88"/></linearGradient></defs>'
 '<polygon fill="#fff" points="82,90 117.5,90 173,156 230,90 265,90 265,226 232,226 232,137 173,201 114.5,137 114.5,226 82,226"/>'
 '<polygon fill="url(#kg)" points="334,91 381,91 318,157 381,226 334,226 274,157"/></svg>')

NAV = [("/", "Início"), ("sistemas.html", "Sistemas"), ("acustica.html", "Acústica"),
       ("obra.html", "Obras"), ("orcamento.html", "Orçamento")]

def header(active):
    links = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV[1:]
    )
    return f"""<header>
  <div class="wrap bar">
    <a class="brand" href="index.html" aria-label="MK Consultoria — início">{LOGO}
      <span class="brandtx"><b>MK Consultoria</b><span>Esquadrias de alumínio</span></span></a>
    <nav aria-label="Navegação principal">{links}</nav>
    <a class="btn btn--solid" href="orcamento.html">Pedir orçamento</a>
  </div>
  <hr class="edge">
</header>"""

def cta(titulo="Quer saber o que o seu vão comporta?",
        texto="Mande a medida aproximada e o tipo de abertura. Respondemos com o sistema indicado e a faixa de preço.",
        rotulo="Enviar medidas", href="orcamento.html"):
    return f"""<section class="cta">
  <div class="wrap cta__in">
    <div><h2>{titulo}</h2><p>{texto}</p></div>
    <a class="btn btn--solid" href="{href}">{rotulo}</a>
  </div>
</section>"""

def footer():
    return f"""<footer>
  <div class="wrap">
    <div class="foot">
      <div>
        <a class="brand" href="index.html" style="margin-bottom:16px">{LOGO}
          <span class="brandtx"><b>MK Consultoria</b><span>Esquadrias de alumínio</span></span></a>
        <p style="max-width:34ch">Esquadrias de alumínio e vidro sob medida. Medição, projeto, fabricação e instalação.</p>
      </div>
      <div><h4>Páginas</h4><ul>
        <li><a href="sistemas.html">Sistemas</a></li>
        <li><a href="acustica.html">Acústica</a></li>
        <li><a href="obra.html">Obras</a></li>
        <li><a href="orcamento.html">Orçamento</a></li>
      </ul></div>
      <div><h4>Atendimento</h4><ul>
        <li><a href="orcamento.html">Pedir orçamento</a></li>
        <li><a href="acustica.html">Desempenho acústico</a></li>
        <li><a href="sistemas.html">Escolher sistema</a></li>
      </ul></div>
    </div>
    <div class="legal">
      <span>MK Consultoria — esquadrias de alumínio e vidro</span>
      <span>São Paulo e região</span>
    </div>
  </div>
</footer>"""

def page(filename, title, desc, active, body, og="img/v9/real/36-full-1280.webp"):
    html = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:image" content="{og}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<a class="skip" href="#main">Ir para o conteúdo</a>
{header(active)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
"""
    (D/filename).write_text(html, encoding="utf-8")
    return html

# ---------------- HOME ----------------
home_body = f"""
<section class="hero" aria-labelledby="h1">
  <img src="img/v9/real/36-full-1280.webp" width="1280" height="960" alt="Fachada com esquadrias de alumínio e ripas de madeira, obra concluída" fetchpriority="high">
  <div class="hero__in">
    <span class="kicker">Alumínio e vidro sob medida</span>
    <h1 id="h1">A esquadria certa<br>começa pela medida.</h1>
    <p>Medição no local, projeto, fabricação e instalação. Sete sistemas, um critério: o vão tem que funcionar em silêncio, luz e uso.</p>
    <div class="hero__act">
      <a class="btn btn--solid" href="orcamento.html">Enviar medidas</a>
      <a class="btn" href="sistemas.html">Ver sistemas</a>
    </div>
    <div class="strip">
      <div><b>7 sistemas</b><span>de correr a pele de vidro</span></div>
      <div><b>Vidro sob medida</b><span>laminado, temperado, acústico</span></div>
      <div><b>Medição no local</b><span>sem gabarito, sem retrabalho</span></div>
    </div>
  </div>
</section>

<section class="band" aria-label="Obras executadas">
  <div class="band__row">
    <figure><img src="img/v9/real/65-wide-1280.webp" width="1280" height="800" alt="Esquadria de correr em varanda, vista interna" loading="lazy"><figcaption>Varanda · correr 4 folhas</figcaption></figure>
    <figure><img src="img/v9/real/24-full-1280.webp" width="1280" height="960" alt="Vão fechado com esquadria de alumínio e vidro" loading="lazy"><figcaption>Vão social · correr 3 folhas</figcaption></figure>
  </div>
</section>

<section aria-labelledby="h2-a">
  <div class="wrap">
    <div class="s-head">
      <div><span class="mono">O que fazemos</span><h2 id="h2-a" style="margin-top:14px">Do vão até a chave<br>na mão.</h2></div>
      <p>Um vão mal resolvido aparece no barulho, na conta de luz e no dia em que a folha não fecha. Trabalhamos para que não apareça em nenhum dos três.</p>
    </div>
    <div class="grid3">
      <div class="card card--dark"><span class="mono">01</span><h3>Medição e projeto</h3><p>Visita técnica, desenho do vão e definição do sistema antes de qualquer corte.</p></div>
      <div class="card card--dark"><span class="mono">02</span><h3>Fabricação</h3><p>Perfil, vidro e ferragem cortados para a medida real, não para a medida de projeto.</p></div>
      <div class="card card--dark"><span class="mono">03</span><h3>Instalação</h3><p>Equipe própria, ajuste de folga e vedação no local. A mesma que mediu.</p></div>
    </div>
  </div>
</section>

<section class="s-paper" aria-labelledby="h2-b">
  <div class="wrap">
    <div class="s-head">
      <div><span class="mono">Sistemas</span><h2 id="h2-b" style="margin-top:14px">Sete formas de<br>resolver um vão.</h2></div>
      <p>Cada sistema existe para um problema: vão largo, pouca parede, exigência acústica, altura total.</p>
    </div>
    <div class="rows">
      <a href="sistemas.html"><span class="n">01</span><h3>Correr</h3><p>Folhas deslizantes, vão largo, sem espaço de giro.</p><span class="arw">→</span></a>
      <a href="sistemas.html"><span class="n">02</span><h3>Maximar</h3><p>Giro para fora com articulação. Ventila sem molhar.</p><span class="arw">→</span></a>
      <a href="sistemas.html"><span class="n">03</span><h3>Pivotante</h3><p>Eixo único, folha grande, abertura total.</p><span class="arw">→</span></a>
      <a href="sistemas.html"><span class="n">04</span><h3>Pele de vidro</h3><p>Estrutura mínima aparente, vidro laminado.</p><span class="arw">→</span></a>
      <a href="sistemas.html"><span class="n">05</span><h3>Acústico</h3><p>Borracha dupla e vidro laminado-acústico.</p><span class="arw">→</span></a>
    </div>
  </div>
</section>

{cta()}
"""

# ---------------- SISTEMAS ----------------
sistemas = [
    ("01", "Correr", "Folhas deslizantes em trilho, sem ocupar espaço de giro.",
     [("Uso", "Varanda, sacada, vão social"), ("Vão típico", "até 4,20 m de largura"),
      ("Vidro", "Laminado 6 a 10 mm"), ("Ponto de atenção", "trilho e drenagem")]),
    ("02", "Maximar", "Folhas que giram para fora e articulam no eixo superior.",
     [("Uso", "Área de serviço, cozinha, quarto"), ("Vão típico", "até 2,40 m"),
      ("Vidro", "Temperado 6 a 8 mm"), ("Ponto de atenção", "abertura para fora")]),
    ("03", "Pivotante", "Eixo único, folha grande, abertura total do vão.",
     [("Uso", "Entrada, sala, varanda gourmet"), ("Vão típico", "até 2,20 m de largura"),
      ("Vidro", "Temperado 8 a 10 mm"), ("Ponto de atenção", "peso da folha")]),
    ("04", "Pele de vidro", "Estrutura mínima aparente com vidro laminado.",
     [("Uso", "Fachada, sacada de alto padrão"), ("Vão típico", "projeto"),
      ("Vidro", "Laminado 8 a 12 mm"), ("Ponto de atenção", "fixação e estanqueidade")]),
    ("05", "Guarda-corpo", "Vidro laminado com fixação pontual ou perfil embutido.",
     [("Uso", "Escada, mezanino, varanda"), ("Altura", "1,10 m conforme norma"),
      ("Vidro", "Laminado 10 a 12 mm"), ("Ponto de atenção", "norma de altura")]),
    ("06", "Box e divisória", "Vidro temperado com ferragem discreta.",
     [("Uso", "Banheiro, escritório, closet"), ("Vão típico", "até 2,00 m"),
      ("Vidro", "Temperado 8 mm"), ("Ponto de atenção", "vedação e roldana")]),
    ("07", "Acústico", "Perfil com dupla borracha e vidro laminado-acústico.",
     [("Uso", "Rua movimentada, avenida, centro"), ("Vão típico", "até 3,00 m"),
      ("Vidro", "Laminado acústico 8+8"), ("Ponto de atenção", "folga e contrapeso")]),
]
sys_rows = "".join(
    f'<div class="row"><span class="n">{n}</span><div><h3>{nome}</h3>'
    f'<p style="margin-top:6px">{desc}</p></div>'
    f'<dl class="spec" style="margin:0">' + "".join(
        f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in specs) + '</dl>'
    f'<a class="btn" href="orcamento.html">Orçar</a></div>'
    for n, nome, desc, specs in sistemas
)

sistemas_body = f"""
<section class="page-hd">
  <div class="wrap">
    <span class="mono">Sistemas</span>
    <h1>Sete sistemas,<br>uma decisão por vão.</h1>
    <p>O sistema certo depende de três coisas: largura do vão, uso do ambiente e o que você precisa barrar — sol, chuva ou barulho.</p>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap">
    <div class="rows">{sys_rows}</div>
    <p class="hint" style="margin-top:20px">Medidas e composições são referência de projeto. A definição final sai da medição no local.</p>
  </div>
</section>
{cta("Não sabe qual sistema é o seu?", "Mande a foto do vão com uma referência de tamanho. Indicamos o sistema e a faixa de preço.", "Enviar foto e medidas")}
"""

# ---------------- ACÚSTICA ----------------
ac_body = f"""
<section class="page-hd">
  <div class="wrap">
    <span class="mono">Acústica</span>
    <h1>O que realmente<br>barra o barulho.</h1>
    <p>Não é o perfil sozinho, nem a marca do vidro. É a combinação: massa do vidro, dupla vedação e a folga que sobra entre folha e marco.</p>
  </div>
</section>

<section class="s-paper" style="padding-top:0">
  <div class="wrap">
    <div class="s-head">
      <div><span class="mono">Composição × desempenho</span><h2 style="margin-top:14px">Quanto cada camada<br>acrescenta.</h2></div>
      <p>Faixas típicas de atenuação por composição de vidro, em janela fechada e vedada. Valores de referência de catálogo — o número final depende do ensaio do conjunto.</p>
    </div>
    <table class="tbl">
      <caption>Atenuação sonora típica (Rw) por composição de vidro</caption>
      <thead><tr><th>Composição</th><th>Espessura</th><th>Faixa típica</th><th>Indicado para</th></tr></thead>
      <tbody>
        <tr><td><b>Monolítico</b></td><td>4 mm</td><td class="rw">25–27 dB</td><td>Rua tranquila, fundos</td></tr>
        <tr><td><b>Monolítico</b></td><td>6 mm</td><td class="rw">27–29 dB</td><td>Bairro residencial</td></tr>
        <tr><td><b>Laminado</b></td><td>8,8 mm</td><td class="rw">31–33 dB</td><td>Avenida, comércio próximo</td></tr>
        <tr><td><b>Laminado acústico</b></td><td>8+8 mm</td><td class="rw">36–40 dB</td><td>Via de tráfego intenso, centro</td></tr>
        <tr><td><b>Insulado acústico</b></td><td>6+12+6 mm</td><td class="rw">33–37 dB</td><td>Conforto térmico com ruído médio</td></tr>
      </tbody>
    </table>
    <p class="note">Rw é o índice de redução sonora ponderado. Cada 10 dB percebidos equivalem, na prática, a metade do volume aparente. A vedação da esquadria pode custar mais desempenho que a troca do vidro — por isso a folga e a borracha entram na conta.</p>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="s-head">
      <div><span class="mono">Os três pontos</span><h2 style="margin-top:14px">Onde o som<br>entra de verdade.</h2></div>
      <p>Vidro bom com marco mal vedado perde para vidro comum bem instalado. A ordem de prioridade é esta.</p>
    </div>
    <div class="grid3">
      <div class="card card--dark"><span class="mono">01</span><h3>Vedação</h3><p>Dupla borracha e escova no trilho. É o item de maior impacto por real investido.</p></div>
      <div class="card card--dark"><span class="mono">02</span><h3>Massa do vidro</h3><p>Laminado pesa mais que monolítico da mesma espessura. Massa é o que barra frequência baixa.</p></div>
      <div class="card card--dark"><span class="mono">03</span><h3>Folga</h3><p>Folha que fecha sem pressão deixa passar. Ajuste de ferragem vale mais que trocar o vidro.</p></div>
    </div>
  </div>
</section>

<section class="s-paper">
  <div class="wrap split">
    <div>
      <span class="mono">Como avaliar</span>
      <h2 style="margin-top:14px;margin-bottom:16px">Três perguntas antes<br>de escolher.</h2>
      <p style="margin-bottom:12px"><b>1.</b> O que está do outro lado? Avenida, escola, obra, bar. Fonte contínua exige massa; fonte de impacto exige vedação.</p>
      <p style="margin-bottom:12px"><b>2.</b> Em que horário o ruído acontece? Se é à noite, o quarto é a prioridade, não a sala.</p>
      <p><b>3.</b> A esquadria atual já fecha bem? Se a folha tem folga, trocar só o vidro resolve pouco.</p>
    </div>
    <div class="ph">
      <img src="img/v9/real/24-full-1280.webp" width="1280" height="960" alt="Vão fechado com esquadria de alumínio e vidro" loading="lazy">
      <span class="tag">Vão social · correr</span>
    </div>
  </div>
</section>

{cta("Quer avaliar o seu caso?", "Diga o que está do outro lado do vão e o horário do ruído. Indicamos a composição e o sistema.", "Avaliar meu vão")}
"""

# ---------------- OBRAS ----------------
obras = [
    ("Varanda · correr 4 folhas", "img/v9/real/65-wide-1280.webp", "1280", "800",
     "Varanda fechada com correr de quatro folhas, sem guia aparente.",
     [("Sistema", "Correr, 4 folhas"), ("Vidro", "Laminado 8 mm"), ("Acabamento", "Alumínio escuro")]),
    ("Vão social · correr 3 folhas", "img/v9/real/24-full-1280.webp", "1280", "960",
     "Vão social com três folhas, vista para jardim, sem soleira aparente.",
     [("Sistema", "Correr, 3 folhas"), ("Vidro", "Laminado 8 mm"), ("Acabamento", "Alumínio claro")]),
    ("Fachada · estrutura aparente", "img/v9/real/36-full-1280.webp", "1280", "960",
     "Fachada com esquadrias escuras e ripas de madeira, estrutura aparente.",
     [("Sistema", "Fachada"), ("Vidro", "Laminado 10 mm"), ("Acabamento", "Alumínio preto")]),
]
obra_cards = "".join(f"""
    <article style="display:grid;gap:18px">
      <div class="ph"><img src="{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy"><span class="tag">{titulo}</span></div>
      <div>
        <h3>{titulo}</h3>
        <p style="color:var(--muted);font-size:var(--fs-15);margin-top:8px;max-width:52ch">{alt}</p>
        <dl class="spec" style="margin-top:16px">
          {''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in specs)}
        </dl>
      </div>
    </article>""" for titulo, src, w, h, alt, specs in obras)

obra_body = f"""
<section class="page-hd">
  <div class="wrap">
    <span class="mono">Obras</span>
    <h1>O que muda quando<br>a medida está certa.</h1>
    <p>Três execuções, com ficha do que foi resolvido. Foto sem ficha não diz nada sobre o vão.</p>
  </div>
</section>
<section class="s-paper" style="padding-top:0">
  <div class="wrap" style="display:grid;gap:clamp(40px,6vw,72px)">{obra_cards}
  </div>
</section>
{cta("Tem um vão parecido?", "Mande a medida e o tipo de abertura. Dizemos o que muda no seu caso.", "Falar sobre meu vão")}
"""

# ---------------- ORÇAMENTO ----------------
orc_body = f"""
<section class="page-hd">
  <div class="wrap">
    <span class="mono">Orçamento</span>
    <h1>Três informações<br>e a gente responde.</h1>
    <p>Não precisa de projeto pronto. Com o tipo de vão, a medida aproximada e um contato, o orçamento sai fechado.</p>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap quote">
    <div class="steps">
      <div class="step"><i>1</i><div><h4>O que você quer resolver</h4><p>Varanda, janela, box, fachada ou guarda-corpo.</p></div></div>
      <div class="step"><i>2</i><div><h4>A medida, mesmo aproximada</h4><p>Largura e altura do vão. Se não souber, mande uma foto com referência de tamanho.</p></div></div>
      <div class="step"><i>3</i><div><h4>Como te chamamos</h4><p>Nome, telefone e o bairro da obra. Respondemos no mesmo dia útil.</p></div></div>
      <hr class="edge" style="margin-top:8px">
      <p class="hint">Atendemos São Paulo e região. Medição no local sem custo para orçamentos aprovados.</p>
    </div>
    <form id="f" novalidate>
      <div class="row2">
        <label>O que é
          <select name="tipo" required>
            <option value="">Selecione</option>
            <option>Varanda / sacada</option><option>Janela</option><option>Porta de correr</option>
            <option>Box / divisória</option><option>Fachada / pele de vidro</option>
            <option>Guarda-corpo</option><option>Outro</option>
          </select>
        </label>
        <label>Sistema (se souber)
          <select name="sistema">
            <option>Não sei — me ajudem</option><option>Correr</option><option>Maximar</option>
            <option>Pivotante</option><option>Pele de vidro</option><option>Guarda-corpo</option>
            <option>Box / divisória</option><option>Acústico</option>
          </select>
        </label>
      </div>
      <div class="row2">
        <label>Largura (m)<input name="larg" inputmode="decimal" placeholder="3,60" required></label>
        <label>Altura (m)<input name="alt" inputmode="decimal" placeholder="2,40" required></label>
      </div>
      <div class="row2">
        <label>Seu nome<input name="nome" autocomplete="name" required></label>
        <label>WhatsApp<input name="tel" inputmode="tel" autocomplete="tel" placeholder="(11) 90000-0000" required></label>
      </div>
      <label>Bairro / cidade da obra<input name="local" placeholder="Vila Madalena, São Paulo" required></label>
      <label>Algo mais?<textarea name="obs" placeholder="Ex.: piso com desnível, precisa de acústica, prazo curto."></textarea></label>
      <button class="btn btn--solid" type="submit">Enviar pedido no WhatsApp</button>
      <p class="hint" id="ok" hidden></p>
    </form>
  </div>
</section>
<script>
(function(){{
  var f=document.getElementById('f'), ok=document.getElementById('ok');
  var tel='5511999999999';
  f.addEventListener('submit', function(e){{
    e.preventDefault();
    var bad=null;
    Array.prototype.forEach.call(f.querySelectorAll('[required]'), function(el){{
      if(!el.value.trim() && !bad) bad=el;
    }});
    if(bad){{ bad.focus(); bad.style.borderColor='#E8A0A0'; return; }}
    var d=new FormData(f), g=function(k){{ return (d.get(k)||'').trim(); }};
    var msg='Orçamento — MK Consultoria\\n'
      +'Tipo: '+g('tipo')+'\\n'+'Sistema: '+g('sistema')+'\\n'
      +'Vão: '+g('larg')+' × '+g('alt')+' m\\n'
      +'Nome: '+g('nome')+'\\n'+'WhatsApp: '+g('tel')+'\\n'+'Local: '+g('local')+'\\n'
      +(g('obs')?'Obs.: '+g('obs')+'\\n':'');
    ok.hidden=false; ok.textContent='Abrindo o WhatsApp com o pedido pronto…';
    window.open('https://wa.me/'+tel+'?text='+encodeURIComponent(msg),'_blank','noopener');
  }});
}})();
</script>
"""

files = {
    "index.html": page("index.html", "MK Consultoria — esquadrias de alumínio e vidro sob medida",
        "Esquadrias de alumínio e vidro sob medida: medição, projeto, fabricação e instalação. Sete sistemas, incluindo solução acústica.", "/", home_body),
    "sistemas.html": page("sistemas.html", "Sistemas — MK Consultoria",
        "Correr, maximar, pivotante, pele de vidro, guarda-corpo, box e sistema acústico: qual usar em cada vão.", "sistemas.html", sistemas_body),
    "acustica.html": page("acustica.html", "Acústica — MK Consultoria",
        "Como reduzir ruído de rua com esquadria: composição de vidro, vedação e folga. Faixas típicas de atenuação.", "acustica.html", ac_body),
    "obra.html": page("obra.html", "Obras — MK Consultoria",
        "Execuções da MK Consultoria com ficha técnica: sistema, vidro e acabamento.", "obra.html", obra_body),
    "orcamento.html": page("orcamento.html", "Orçamento — MK Consultoria",
        "Envie tipo de vão, medida aproximada e contato. Orçamento de esquadria de alumínio respondido no mesmo dia útil.", "orcamento.html", orc_body),
}
(D/"assets/site.css").write_text(CSS.strip(), encoding="utf-8")
for name, html in files.items():
    (D/name).write_text(html, encoding="utf-8")
    print(name, len(html))
print("css", len(CSS))
