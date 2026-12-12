---
layout: default
adl_page: ia-acerca
title: Acerca de
permalink: /ia-al-dia/acerca/
---
<section class="page container narrow">
  <div class="eyebrow">Acerca del proyecto</div>
  <h1>Un observatorio de IA pensado para aprender, no solo para enterarse.</h1>
  <p class="lead">IA al Día selecciona y consolida cada semana las noticias más importantes y críticas sobre inteligencia artificial, convirtiéndolas en explicaciones contrastadas y útiles para estudiantes, docentes y personas interesadas en comprender el impacto social de esta tecnología.</p>

  <div class="info-card" style="margin: 1.5rem 0 2rem 0;">
    <h3>Liderazgo del proyecto</h3>
    <p>Este proyecto es liderado por el <strong>Ingeniero Leonardo Arias-Alemán</strong> y hace parte de <a href="{{ '/' | relative_url }}"><strong>Arias-Data-Lab</strong></a>, un espacio dedicado a tecnología, datos y educación con criterio humano. Contacto: <a href="https://www.linkedin.com/company/ariasdatalab/" rel="noopener noreferrer">Arias Data Lab en LinkedIn</a>. <a href="{{ '/banco-problemas-caribe/acerca-de.html' | relative_url }}">Consultar perfil profesional y académico ↗</a>.</p>
  </div>

  <div class="info-grid">
    <div class="info-card"><h3>Qué prioriza</h3><p>Seguridad y alineación, agentes autónomos, educación, empleo, regulación, geopolítica, deepfakes, ciberseguridad, energía, privacidad, derechos de autor y aplicaciones socialmente valiosas.</p></div>
    <div class="info-card"><h3>Qué evita</h3><p>Titulares sensacionalistas, rumores sin respaldo, predicciones presentadas como hechos y noticias repetidas sin información nueva.</p></div>
    <div class="info-card"><h3>Cómo clasifica</h3><p>Cada edición procura diferenciar entre <strong>hechos</strong>, <strong>declaraciones</strong>, <strong>estudios</strong>, <strong>proyecciones</strong> y <strong>controversias</strong>, e incorpora un nivel de criticidad.</p></div>
    <div class="info-card"><h3>Para el aula</h3><p>Además del consolidado, cada publicación incluye preguntas de discusión y conceptos que pueden convertirse en actividades cortas de pensamiento crítico.</p></div>
  </div>

  <h2>Fuentes potenciales</h2>
  <p>El agente no depende de un único medio. Utiliza una política de búsqueda y contraste que da prioridad a fuentes periodísticas, científicas, técnicas y oficiales reconocidas.</p>

  <div class="info-grid">
    <div class="info-card"><h3>Periodismo internacional</h3><p>Reuters, Associated Press, BBC, AFP, The New York Times, Financial Times y Bloomberg Technology.</p></div>
    <div class="info-card"><h3>Ciencia y divulgación rigurosa</h3><p>MIT Technology Review, Nature, Science, Quanta Magazine, New Scientist, universidades y centros de investigación.</p></div>
    <div class="info-card"><h3>Tecnología e industria</h3><p>Ars Technica, Wired, The Verge e IEEE Spectrum.</p></div>
    <div class="info-card"><h3>IA y Machine Learning</h3><p>arXiv (cs.AI, cs.LG y stat.ML), The Batch de DeepLearning.AI y VentureBeat AI.</p></div>
    <div class="info-card"><h3>Organismos y regulación</h3><p>UNESCO, OCDE, NIST, Comisión Europea, reguladores, gobiernos y documentos oficiales.</p></div>
    <div class="info-card"><h3>Fuentes primarias</h3><p>OpenAI, Anthropic, Google DeepMind, Microsoft, Meta, NVIDIA y otras organizaciones, cuando la noticia trate sobre sus propios anuncios o investigaciones.</p></div>
  </div>

  <p><strong>Importante:</strong> un preprint de arXiv no se presenta como evidencia revisada por pares, y un comunicado corporativo se trata como fuente primaria de lo que una empresa afirma, no como validación independiente de esa afirmación. En temas polémicos o extraordinarios se busca corroboración adicional.</p>

  <h2>Cómo se genera una edición</h2>
  <p>Todos los <strong>domingos a las 8:00 a. m. (hora de Colombia)</strong>, un workflow programado en GitHub Actions ejecuta un agente editorial en Python. El agente revisa la semana que termina ese domingo, busca los desarrollos mundiales más importantes y críticos, consolida historias relacionadas, genera una entrada en Markdown y conserva un historial básico para reducir duplicados. Después crea una infografía semanal y publica el sitio nuevamente con GitHub Pages.</p>

  <h2>Transparencia</h2>
  <p>La automatización puede equivocarse. Por eso las fuentes se enlazan y se invita al lector a revisar la noticia original. Las afirmaciones extraordinarias deben tratarse con especial cautela, y las opiniones de directivos, investigadores o políticos no se presentan como hechos demostrados. El sitio también publica telemetría técnica de consumo de la API para hacer visible el costo aproximado de cada consolidado.</p>
</section>
