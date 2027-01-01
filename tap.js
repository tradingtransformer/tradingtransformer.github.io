/* Counts App Store taps by source, page and place, e.g. "Tap GoogleAd blog/best-private-ai-app top" (owner, 2027-01-01).
   Nothing about the person: no search words, no id. The source is kept in this browser tab only and goes when the tab closes.
   Counted in Reddit's pixel, which every page already loads; our own browsers (?count=off) and test runs are left out there. */
(function (w, d) {
  function from(search, ref, host) {
    var q = new URLSearchParams(search), u = (q.get('utm_source') || '').toLowerCase(), h = '';
    try { h = new URL(ref).hostname.replace(/^www\./, ''); } catch (e) {}
    if (q.has('gclid') || q.has('gbraid') || q.has('wbraid')) return 'GoogleAd';
    if (q.has('msclkid')) return 'BingAd';
    if (/meta|facebook|instagram/.test(u) || q.has('fbclid')) return 'Meta';
    if (q.has('rdt_cid') || /reddit/.test(u)) return 'Reddit';
    if (/chatgpt|openai|perplexity|claude|gemini|copilot/.test(u)) return 'AIChat';
    if (!h) return 'Direct';
    if (h === host.replace(/^www\./, '')) return 'OurSite';
    if (/(^|\.)(chatgpt\.com|openai\.com|perplexity\.ai|claude\.ai|gemini\.google\.com|copilot\.microsoft\.com)$/.test(h)) return 'AIChat';
    if (/^(.+\.)?google\.[a-z.]+$/.test(h)) return 'GoogleSearch';
    if (/(^|\.)bing\.com$/.test(h)) return 'BingSearch';
    if (/(^|\.)(duckduckgo\.com|yahoo\.[a-z.]+|ecosia\.org|search\.brave\.com|yandex\.[a-z.]+|baidu\.com|naver\.com|seznam\.cz|qwant\.com|startpage\.com)$/.test(h)) return 'OtherSearch';
    if (/(^|\.)reddit\.com$/.test(h)) return 'Reddit';
    if (/(^|\.)(facebook|instagram)\.com$/.test(h)) return 'Meta';
    if (/(^|\.)github\.com$/.test(h)) return 'GitHub';
    return 'OtherSite';
  }
  function page(path) { return (path.replace(/^\/|\.html$/g, '').replace(/(^|\/)index$/, '$1').replace(/\/$/, '') || 'home'); }
  function place(a) {
    if (a.closest('nav,.tt-get') || (a.closest('header') && a.getBoundingClientRect().top < 70)) return 'menu';
    if (a.closest('footer')) return 'footer';
    var y = a.getBoundingClientRect().top + w.pageYOffset, all = d.documentElement.scrollHeight;
    return y < w.innerHeight ? 'top' : y < all * 0.66 ? 'middle' : 'end';
  }
  function send(name) { if (w.rdt) w.rdt('track', 'Custom', { customEventName: name.slice(0, 100) }); }
  if (!/(^|\.)tradingtransformer\.com$/.test(location.hostname)) return;
  var now = from(location.search, d.referrer, location.hostname), was = null, src = now;
  try { was = sessionStorage.getItem('tt_src'); } catch (e) {}
  // A page opened from our own page keeps the first source; coming back from a search or an ad is a new one.
  if (now === 'OurSite' || (now === 'Direct' && was)) src = was || now;
  else { try { sessionStorage.setItem('tt_src', now); } catch (e) {} }
  if (src === now && now !== was && now !== 'OurSite') send('Visit ' + now);
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href*="apps.apple.com"]');
    if (a) send('Tap ' + src + ' ' + page(location.pathname) + ' ' + place(a));
  }, true);
})(window, document);
