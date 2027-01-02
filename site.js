/* TM Controladoria: menu, eventos de contato, formulário e aviso de cookies.
   O ID do Google Analytics vem do atributo data-ga da tag <script> (build.py, GA4_ID).
   Sem ID, nada de medição é carregado e o aviso de cookies não aparece. */
(function () {
  var GA = document.currentScript.getAttribute('data-ga') || '';
  var CHAVE = 'tm-cookies';

  /* --- Menu --- */
  var botao = document.getElementById('navToggle'), menu = document.getElementById('navLinks');
  if (botao && menu) {
    botao.addEventListener('click', function () {
      botao.setAttribute('aria-expanded', menu.classList.toggle('is-open'));
    });
    menu.addEventListener('click', function (ev) {
      if (ev.target.tagName === 'A') {
        menu.classList.remove('is-open');
        botao.setAttribute('aria-expanded', 'false');
      }
    });
  }
  /* Submenus: abrir um fecha o outro; clicar fora ou apertar Esc também fecha. */
  var subs = [].slice.call(document.querySelectorAll('.nav-sub'));
  document.addEventListener('click', function (ev) {
    subs.forEach(function (s) { if (!s.contains(ev.target)) s.open = false; });
  });
  document.addEventListener('keydown', function (ev) {
    if (ev.key !== 'Escape') return;
    subs.forEach(function (s) { if (s.open) { s.open = false; s.querySelector('summary').focus(); } });
  });

  /* --- Google Analytics: só carrega depois do aceite --- */
  var ligado = false;
  function lerEscolha() { try { return localStorage.getItem(CHAVE); } catch (err) { return null; } }
  function gravarEscolha(v) { try { localStorage.setItem(CHAVE, v); } catch (err) {} }
  function gtag() { window.dataLayer.push(arguments); }
  if (GA) {
    window.dataLayer = window.dataLayer || [];
    window.gtag = gtag;
    gtag('consent', 'default', {
      analytics_storage: 'denied', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied'
    });
  }
  function ligarAnalytics() {
    if (!GA) return;
    window['ga-disable-' + GA] = false;
    gtag('consent', 'update', { analytics_storage: 'granted' });
    if (ligado) return;
    ligado = true;
    gtag('js', new Date());
    gtag('config', GA);
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(GA);
    document.head.appendChild(s);
  }
  function desligarAnalytics() {
    if (!GA) return;
    window['ga-disable-' + GA] = true;
    gtag('consent', 'update', { analytics_storage: 'denied' });
    document.cookie.split(';').forEach(function (c) {
      var nome = c.split('=')[0].trim();
      if (nome.indexOf('_ga') !== 0) return;
      ['', '; domain=' + location.hostname, '; domain=.' + location.hostname].forEach(function (d) {
        document.cookie = nome + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + d;
      });
    });
  }
  function evento(nome, dados) {
    if (GA && lerEscolha() === 'aceito') gtag('event', nome, dados || {});
  }

  /* --- Eventos de contato --- */
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href]');
    if (!a) return;
    var h = a.getAttribute('href'), dados = { pagina: location.pathname, texto_link: a.textContent.trim().slice(0, 80) };
    if (h.indexOf('https://wa.me/') === 0) evento('clique_whatsapp', dados);
    else if (h.indexOf('tel:') === 0) evento('clique_telefone', dados);
    else if (h.indexOf('mailto:') === 0) evento('clique_email', dados);
  });

  /* --- Aviso de cookies --- */
  function mostrarAviso() {
    if (document.getElementById('avisoCookies')) return;
    var d = document.createElement('div'), raiz = document.documentElement.classList, vigia;
    d.id = 'avisoCookies';
    d.className = 'cookies';
    d.setAttribute('role', 'region');
    d.setAttribute('aria-label', 'Aviso de cookies');
    d.innerHTML = '<p class="cookies-longo">Usamos cookies do Google Analytics para saber quais páginas ajudam mais. Eles só são ativados se você aceitar. ' +
      '<a href="/politica-de-privacidade/">Política de privacidade</a></p>' +
      '<p class="cookies-curto">Cookies de medição, só se você aceitar. <a href="/politica-de-privacidade/">Saiba mais</a></p>' +
      '<div class="cookies-acoes"><button type="button" class="btn btn--green" data-escolha="recusado">Recusar</button>' +
      '<button type="button" class="btn btn--green" data-escolha="aceito">Aceitar</button></div>';
    d.addEventListener('click', function (ev) {
      var v = ev.target.getAttribute('data-escolha');
      if (!v) return;
      gravarEscolha(v);
      if (v === 'aceito') ligarAnalytics(); else desligarAnalytics();
      if (vigia) vigia.disconnect();
      raiz.remove('com-aviso', 'aviso-recuado');
      d.remove();
    });
    /* No celular, o aviso sai da frente enquanto o botão principal do topo está na tela (o recuo está no styles.css) */
    var principal = document.querySelector('.hero-actions .btn--gold');
    if (principal && 'IntersectionObserver' in window) {
      raiz.add('aviso-recuado');
      vigia = new IntersectionObserver(function (v) { raiz.toggle('aviso-recuado', v[v.length - 1].isIntersecting); });
      vigia.observe(principal);
    }
    raiz.add('com-aviso');
    document.body.appendChild(d);
  }
  if (GA) {
    var escolha = lerEscolha();
    if (escolha === 'aceito') ligarAnalytics();
    else if (escolha !== 'recusado') mostrarAviso();
    document.querySelectorAll('[data-cookies]').forEach(function (b) { b.addEventListener('click', mostrarAviso); });
  }

  /* --- Mapa da página inicial: só carrega quando aparece na tela --- */
  var mapa = document.querySelector('[data-mapa]');
  if (mapa && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (vistos, obs) {
      if (!vistos.some(function (v) { return v.isIntersecting; })) return;
      obs.disconnect();
      var f = document.createElement('iframe');
      f.src = mapa.getAttribute('data-mapa');
      f.title = 'Mapa com a localização do escritório da TM em Uberaba';
      f.referrerPolicy = 'no-referrer-when-downgrade';
      mapa.replaceChildren(f);
    }).observe(mapa);
  }

  /* --- Pedido no topo da página inicial: monta a mensagem e abre o WhatsApp --- */
  var pedido = document.querySelector('form[data-whatsapp]');
  if (pedido) {
    pedido.addEventListener('submit', function (ev) {
      ev.preventDefault();
      function campo(n) { return pedido.querySelector('[data-campo=' + n + ']').value.trim(); }
      var empresa = campo('empresa');
      var texto = 'Olá! Vim pelo site da TM e quero solicitar o diagnóstico tributário.\n\nNome: ' + campo('nome') +
        (empresa ? '\nEmpresa: ' + empresa : '') + '\nO que preciso: ' + campo('mensagem');
      var url = pedido.getAttribute('data-whatsapp') + '?text=' + encodeURIComponent(texto);
      evento('envio_formulario', { pagina: location.pathname, canal: 'whatsapp' });
      var aba = window.open(url, '_blank');
      if (aba) aba.opener = null; else location.href = url;
    });
  }

  /* --- Formulário de diagnóstico (Web3Forms) --- */
  var form = document.querySelector('form[data-form]');
  if (form && window.fetch) {
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var aviso = form.querySelector('.form-aviso'), enviar = form.querySelector('button[type=submit]');
      enviar.disabled = true;
      aviso.className = 'form-aviso';
      aviso.textContent = 'Enviando...';
      fetch(form.action, { method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(form) })
        .then(function (r) { return r.json().then(function (j) { if (!r.ok || !j.success) throw new Error(); }); })
        .then(function () {
          form.reset();
          aviso.className = 'form-aviso is-ok';
          aviso.textContent = 'Recebemos a sua mensagem. Vamos responder pelo WhatsApp que você informou.';
          evento('envio_formulario', { pagina: location.pathname });
        })
        .catch(function () {
          aviso.className = 'form-aviso is-erro';
          aviso.textContent = 'Não foi possível enviar agora. Tente de novo ou fale com a gente pelo WhatsApp (34) 3325-3919.';
        })
        .then(function () { enviar.disabled = false; });
    });
  }
})();
