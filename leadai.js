/* Diagnostika24: kiekviena formos užklausa, be Formspree, nukeliauja ir į Pulsą (lapas „Leadai“).
   Raktas viešas, bet jis leidžia įrašyti tik „Svetainė“ tipo eilutes. */
(function () {
  var URL = 'https://script.google.com/macros/s/AKfycbzAndbWtWkfiQPIhSQKi2mJ3MZTSDFMMIMPcXbKElfpcOoGaxvAHK9TSkH9r0Sbd_fa7g/exec';
  var RAKTAS = 'd24-svetaine-7k2p';
  var FORMOS = {
    contactForm: { vardas: 'name', nr: 'phone', auto: 'car', paslauga: 'service', zinute: 'message', puslapis: 'Pagrindinis' },
    'order-form': { nr: 'telefonas', skelbimas: 'skelbimas', zinute: 'zinute', paslauga: 'Patikra prieš pirkimą', puslapis: 'Patikra prieš pirkimą' },
    'vilnius-form': { vardas: 'name', nr: 'phone', auto: 'car', paslauga: 'service', zinute: 'message', puslapis: 'Vilnius' }
  };
  document.addEventListener('submit', function (e) {
    var f = e.target, map = f && FORMOS[f.id];
    if (!map || !f.checkValidity()) return;
    var d = new URLSearchParams({ t: RAKTAS, tipas: 'svetaine' });
    Object.keys(map).forEach(function (k) {
      var el = f.elements[map[k]];
      d.append(k, el ? String(el.value || '').trim() : map[k]);
    });
    var gotcha = f.elements._gotcha;
    if (gotcha) d.append('hp', gotcha.value);
    // Pirma fetch: reklamų blokatoriai sustabdo sendBeacon. Jei fetch nepavyksta – bandomas sendBeacon (dublikatus lapas atmeta)
    var atsarga = function () { try { navigator.sendBeacon(URL, d); } catch (_) {} };
    try {
      fetch(URL, { method: 'POST', body: d, mode: 'no-cors', credentials: 'omit', keepalive: true }).catch(atsarga);
    } catch (_) { atsarga(); }
  }, true);
})();
