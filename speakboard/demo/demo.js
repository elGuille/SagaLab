// Preserve the campaign for known placements. Umami also records store_click with the page path.
const channel = new URLSearchParams(location.search).get('utm_source');
const language = document.documentElement.lang;
const placements = ['reviewland', 'reditor', 'doravideo', 'sagalab', 'reddit', 'instagram', 'shorts'];
if (placements.includes(channel)) {
  const button = document.querySelector('#get-keyboard');
  const url = new URL(button.href);
  url.searchParams.set('ct', 'reply-' + language + '-' + channel);
  button.href = url.toString();
}
const video = document.querySelector('video');
for (const [action, eventName] of [['play', 'dictation_demo_play'], ['ended', 'dictation_demo_complete']]) {
  video.addEventListener(action, () => window.umami?.track(eventName, {language}), {once: true});
}
