/* The guided tour: walks a person through the studio one control at a time, with the control lit up and a short note beside it.
   Loaded by studio.html, characters.html and scenes.html. It adds a "? Guide" button to the page's header, starts by itself the first time each
   screen is seen (the story list, an open story, the Characters page, the Scenes page) and can be started again from the button at any time.
   A step whose control is not on screen (hidden, or not part of this kind of story) is left out. To change the tour, edit TOURS. */
(() => {
  const TOURS = {
    home: [
      {welcome: true, title: 'Welcome to story-forge', text: 'This studio turns an idea into a narrated, animated story. You say what you want in plain words; the studio writes, draws, voices and builds it. This short tour shows where everything is. Use Next, or the arrow keys.'},
      {sel: '#homeGrid', title: 'Your stories', text: 'Every story you have is a card here. Click a card to open it: you can watch it, change it by chat, and make the final video.'},
      {sel: '#bAddStory', title: 'Start a new story', text: 'Press this, choose the kind of story, give it a title, choose its language and write a few sentences about what happens. The studio does the first version for you; you can change everything afterwards.'},
      {sel: '#hStories', title: 'Kinds of story', text: 'A film is a narrated 3D animation. A story book is an interactive page to play. A cinematic story is hand-drawn 2D. Claymation is a film shown as stop-motion clay. A Tech timeline is a 3D technology history explainer. A presentation is a slide deck you make by chat and edit like slides, with narration, music and nine styles. A pixel story, a life story, a shadow puppet story, a whiteboard story and a map story are narrated videos drawn in their own styles. You pick the kind when you add a story.'},
      {sel: '#hLibrary', title: 'Library', text: 'Everything you can reuse in any story, in five sections. Characters: make one from words, pictures, a video or the web, give it a voice and walk around it in 3D. Scenes: build a place with your characters standing in it, and start any story from it. Voices: keep voices to reuse (a speaker, pace and pitch, your own recordings, or an ElevenLabs voice), get voices for other languages, or ask the assistant for them. Music you have saved. Skills: your house styles and the kinds of story you can add.'},
      {sel: '#chatcol', title: 'The chat', text: 'With no story open, the chat can answer questions about the studio. Inside a story it is how you change that story.'},
      {sel: '#bSettings', title: 'Settings', text: 'The studio\'s colours, the AI models that run on this computer (optional: quick writing jobs become free and private), the AI agents that do the work in the chat (Antigravity, Claude Code, Codex, Gemini) with the model each uses and which one does stories, characters, scenes and voices, and this guide and the welcome to play again.'},
      {sel: '#bGuide', title: 'This guide', text: 'Open a story and the guide continues there. You can start it again from this button whenever you like.'},
    ],
    story: [
      {title: 'Inside a story', text: 'This is the story board. The picture is in the middle, the story\'s parts are on the left, and the chat is on the right. A quick look at each.'},
      {sel: '#posts', title: 'Posts', text: 'What to paste beside the video on YouTube and LinkedIn: a title, a description and hashtags. Write your own, or press "Write them for me" and the assistant writes them from this story. Copy puts each block on the clipboard.'},
      {sel: '#stage', title: 'The preview', text: 'The story as it is now. A film shows its draft video; a story book or a drawn story plays right here. Watch it after every change.'},
      {sel: '#prompt', title: 'Change it by talking', text: 'Type what you want in your own words: "make the kitten orange", "add a line where she laughs", "slower music". Press Enter to send. The studio makes the change and tells you what it did.'},
      {sel: '#bMic', title: 'Dictate', text: 'Say it instead of typing.'},
      {sel: '#bAttach', title: 'Show an example', text: 'Attach, paste or drop a picture, video, sound or document, and say what it is an example of.'},
      {sel: '#agent', title: 'Who does the work', text: 'The AI agent that carries out your requests. If none is available the studio tells you how to sign in.'},
      {sel: '#flow', title: 'Progress', text: 'While the studio works, each step shows here: writing, voices, building, preview.'},
      {sel: '#strip', title: 'Frames', text: 'Pictures from along the film. Click one, then type: the chat knows which moment you mean.'},
      {sel: '#tl', title: 'Timeline', text: 'Every spoken line in order. Click a line to jump there and point the chat at it.'},
      {sel: '.tabs.instory', title: 'The story\'s parts', text: 'Script holds the words. Characters holds who is in it and how they look. Sound holds voices, music and effects. Share makes versions for YouTube and Instagram. You can edit these by hand, or just ask in the chat.'},
      {sel: '.tabs.studio', title: 'For every story', text: 'People builds a character with a real face from a photo, a video or the camera. Skills are your house styles and recipes, and add new kinds of story.'},
      {sel: '#cine', title: 'Video and voice-over', text: 'For a drawn story: make the MP4 video here, and change the narrator, the look and the sound levels without the chat.'},
      {sel: '#bUndoTop', title: 'Undo', text: 'Takes back the last change the chat made.'},
      {sel: '#bVer', title: 'Versions', text: 'Save the story as it is now under a name, and come back to it later. Do this before a big change.'},
      {sel: '#bPreview', title: 'Rebuild the preview', text: 'Builds the voices, music, scene and draft video again. The chat does this by itself after a change; use it after editing by hand.'},
      {sel: '#bRender', title: 'Render the video', text: 'When the preview looks right, this makes the full-quality video with sound. It takes a few minutes.'},
      {sel: '#bShareTop', title: 'Share', text: 'Titles, descriptions and versions sized for YouTube and Instagram.'},
      {sel: '#bHome', title: 'Back to your stories', text: 'Returns to the list. That is the whole studio: open a story, say what you want, watch, repeat.'},
    ],
    characters: [
      {title: 'Characters', text: 'A character is made once here and reused in any story. This tour shows the four ways to make one and what you can do with it.'},
      {sel: '#bNew', title: 'New character', text: 'Give a name and say who they are. Leave "Let the assistant design them" ticked and the studio designs the look and picks a voice.'},
      {sel: '#wQ', title: 'From the web', text: 'Type a name and press Look up to find it on Wikipedia, then Bring in. The picture becomes a reference to design from, kept with its credit and licence.'},
      {sel: '#list', title: 'Your characters', text: 'Click one to open it. The chips on each card show what it has: a 3D body, a model, a picture, a voice.'},
      {sel: '#main', title: 'The character', text: 'The 3D view (drag to walk around), the description, the body and its colours, the voice with a Listen button, reference pictures, and "Use in a story" at the bottom.'},
      {sel: '#bSave', title: 'Save and update pictures', text: 'After changing the body or colours, press this: the studio builds the portrait and the 3D model again.'},
      {sel: '#vPlay', title: 'Voice', text: 'Choose a voice, adjust speed and pitch, and press Listen. With an ElevenLabs key you can also design a voice from a description.'},
      {sel: '#bUse', title: 'Use in a story', text: 'Choose a story and press Add to story. A film gets the body and voice; a story book gets the picture and the 3D model; a drawn story gets the description to draw from.'},
      {sel: '#chatcol', title: 'Talk it through', text: 'Each character has its own chat. Describe a change ("give her a red scarf and a deeper voice") or attach pictures or a video to design from.'},
      {sel: 'header a.btn', title: 'Back to your stories', text: 'Returns to the studio. You can start this guide again from the Guide button.'},
    ],
    scenes: [
      {title: 'Scenes', text: 'A scene is a place with your characters already standing in it. You build it once here and start any story from it. This tour shows how.'},
      {sel: '#bNew', title: 'New scene', text: 'Give it a name, say what the place is, and choose what it is built on: a park, a street, a kitchen and more. Leave "Let the assistant set it up" ticked and the studio chooses who stands where.'},
      {sel: '#list', title: 'Your scenes', text: 'Click one to open it. Each card shows the place and how many characters are in it.'},
      {sel: '#stage', title: 'The scene', text: 'The 3D view: drag to walk around, or press Stand inside to see it at eye height. Picture shows the still the studio took.'},
      {sel: '#fSet', title: 'The place and time of day', text: 'Change what the scene is built on. A park, a street and a forest can also be set at evening.'},
      {sel: '#planBox', title: 'Who stands where', text: 'The floor seen from above. Drag a character to their spot and drag the small dot to turn them. With the keyboard: Tab to a character, arrow keys move, [ and ] turn.'},
      {sel: '#pick', title: 'Add characters', text: 'Choose anyone from your character library and press Add to scene. The rows below hold the same spots as numbers, with a Remove button.'},
      {sel: '#bSave', title: 'Save and update picture', text: 'After a change, press this: the studio builds the scene again, takes a new picture and updates the 3D view. It takes a few seconds.'},
      {sel: '#bUse', title: 'Use in a story', text: 'Choose a story and press Add to story. A film gets the characters and the place ready to build; a story book gets the picture and the 3D model; a drawn story gets the description and the picture to draw from.'},
      {sel: '#chatcol', title: 'Talk it through', text: 'Each scene has its own chat. Say what you want ("make it evening and put Pepper by the bench") and the assistant changes the scene and checks the picture.'},
      {sel: 'header a.btn', title: 'Back to your stories', text: 'Returns to the studio. You can start this guide again from the Guide button.'},
    ],
  };

  const $ = s => document.querySelector(s), KEY = t => 'sf-guide-' + t;
  const seen = t => { try { return localStorage.getItem(KEY(t)) === '1'; } catch (e) { return true; } };
  const mark = t => { try { localStorage.setItem(KEY(t), '1'); } catch (e) {} };
  const own = () => location.pathname.startsWith('/characters') ? 'characters' : location.pathname.startsWith('/scenes') ? 'scenes' : '';       /* a page with a tour of its own */
  const which = () => own() || (document.body.classList.contains('home') ? 'home' : 'story');
  const shown = el => { if (!el || el.hidden) return false; const r = el.getBoundingClientRect(); return r.width > 4 && r.height > 4 && getComputedStyle(el).visibility !== 'hidden'; };

  const css = document.createElement('style');
  css.textContent = `
    #bGuide { white-space:nowrap; }
    #gdShade { position:fixed; inset:0; z-index:900; }
    #gdRing { position:fixed; z-index:901; border-radius:10px; pointer-events:none; box-shadow:0 0 0 3px var(--accent,#ff7a59), 0 0 0 9999px rgba(0,0,0,.62); transition:left .18s, top .18s, width .18s, height .18s; }
    #gdRing.none { box-shadow:0 0 0 9999px rgba(0,0,0,.62); }
    #gdCard { position:fixed; z-index:902; width:min(360px, calc(100vw - 24px)); background:var(--panel,#1c1f26); color:var(--text,#e8eaf0); border:1px solid var(--line,#2b303b); border-radius:14px; padding:14px 16px 12px; box-shadow:0 16px 44px rgba(0,0,0,.5); font-size:14px; line-height:1.45; }
    #gdCard h3 { margin:0 0 6px; font-size:16px; } #gdCard p { margin:0 0 12px; }
    #gdCard .gdRow { display:flex; align-items:center; gap:8px; } #gdCard .gdCount { flex:1; color:var(--dim,#939aab); font-size:12px; }
    #gdCard button { font:inherit; font-size:13px; padding:6px 12px; border-radius:8px; border:1px solid var(--line,#2b303b); background:var(--raised,#2a2f3a); color:inherit; cursor:pointer; }
    #gdCard button.go { background:var(--accent,#ff7a59); color:var(--on,#231008); border-color:transparent; font-weight:600; }
    #gdCard button:focus-visible { outline:2px solid var(--accent,#ff7a59); outline-offset:2px; }
    @media (prefers-reduced-motion: reduce) { #gdRing { transition:none; } }`;
  document.head.appendChild(css);

  let tour = null, steps = [], at = 0, shade, ring, card, back = null;

  function place() {
    if (!tour) return; const s = steps[at], el = s.sel && $(s.sel), vw = innerWidth, vh = innerHeight, cw = card.offsetWidth, ch = card.offsetHeight;
    if (!el) { ring.className = 'none'; Object.assign(ring.style, {left: vw / 2 + 'px', top: vh / 2 + 'px', width: '0px', height: '0px'});
      Object.assign(card.style, {left: Math.max(12, (vw - cw) / 2) + 'px', top: Math.max(12, (vh - ch) / 2) + 'px'}); return; }
    const r = el.getBoundingClientRect(), pad = 6, x = Math.max(4, r.left - pad), y = Math.max(4, r.top - pad), w = Math.min(vw - 4, r.right + pad) - x, h = Math.min(vh - 4, r.bottom + pad) - y;
    ring.className = ''; Object.assign(ring.style, {left: x + 'px', top: y + 'px', width: w + 'px', height: h + 'px'});
    const gap = 14, room = {below: vh - (y + h), above: y, right: vw - (x + w), left: x}; let cx, cy;          // put the note where there is most room
    if (room.below >= ch + gap + 8) { cy = y + h + gap; cx = x + w / 2 - cw / 2; }
    else if (room.above >= ch + gap + 8) { cy = y - gap - ch; cx = x + w / 2 - cw / 2; }
    else if (room.right >= cw + gap + 8) { cx = x + w + gap; cy = y + h / 2 - ch / 2; }
    else if (room.left >= cw + gap + 8) { cx = x - gap - cw; cy = y + h / 2 - ch / 2; }
    else { cx = vw - cw - 16; cy = vh - ch - 16; }                                                             // a control that fills the screen: the note sits in its corner
    Object.assign(card.style, {left: Math.min(vw - cw - 12, Math.max(12, cx)) + 'px', top: Math.min(vh - ch - 12, Math.max(12, cy)) + 'px'});
  }

  function show(i) {
    at = i; const s = steps[at], el = s.sel && $(s.sel), last = at === steps.length - 1;
    card.innerHTML = `<h3 id="gdT"></h3><p id="gdP"></p><div class="gdRow"><span class="gdCount">${at + 1} of ${steps.length}</span><button id="gdSkip">${last ? 'Close' : 'Skip'}</button>${s.welcome && window.sfWelcome ? '<button id="gdWel" title="Play the animated welcome again">▶ Welcome</button>' : ''}${at ? '<button id="gdBack">Back</button>' : ''}${last ? '' : '<button id="gdNext" class="go">Next</button>'}</div>`;
    $('#gdT').textContent = s.title; $('#gdP').textContent = s.text;
    $('#gdSkip').onclick = stop; if ($('#gdWel')) $('#gdWel').onclick = () => { stop(); window.sfWelcome.start(); }; if (at) $('#gdBack').onclick = () => show(at - 1); if (!last) $('#gdNext').onclick = () => show(at + 1); else $('#gdSkip').className = 'go';
    if (el) el.scrollIntoView({block: 'nearest', inline: 'nearest'});
    place(); requestAnimationFrame(place); (last ? $('#gdSkip') : $('#gdNext')).focus();
  }

  function keys(e) {
    if (!tour) return;
    if (e.key === 'Escape') { e.preventDefault(); stop(); }
    else if (e.key === 'ArrowRight' && at < steps.length - 1) { e.preventDefault(); show(at + 1); }
    else if (e.key === 'ArrowLeft' && at) { e.preventDefault(); show(at - 1); }
    else if (e.key === 'Tab') { const b = [...card.querySelectorAll('button')], i = b.indexOf(document.activeElement); e.preventDefault(); b[(i + (e.shiftKey ? b.length - 1 : 1)) % b.length].focus(); }   // keep the keyboard inside the note
  }

  function start(name) {
    if (tour) stop(); name = name || which(); steps = TOURS[name].filter(s => !s.sel || shown($(s.sel))); if (steps.length < 2) return;
    tour = name; back = document.activeElement;
    shade = Object.assign(document.createElement('div'), {id: 'gdShade'}); ring = Object.assign(document.createElement('div'), {id: 'gdRing'});
    card = Object.assign(document.createElement('div'), {id: 'gdCard'}); card.setAttribute('role', 'dialog'); card.setAttribute('aria-modal', 'true'); card.setAttribute('aria-labelledby', 'gdT'); card.setAttribute('aria-describedby', 'gdP');
    document.body.append(shade, ring, card); addEventListener('keydown', keys, true); addEventListener('resize', place); addEventListener('scroll', place, true); show(0);
  }

  function stop() {
    if (!tour) return; mark(tour); tour = null; [shade, ring, card].forEach(n => n.remove());
    removeEventListener('keydown', keys, true); removeEventListener('resize', place); removeEventListener('scroll', place, true); if (back && back.focus) back.focus();
  }

  const btn = Object.assign(document.createElement('button'), {id: 'bGuide', type: 'button', textContent: '? Guide', title: 'A short tour of this screen: what each part is for'});
  btn.onclick = () => start(); const head = $('header'); if (head) head.insertBefore(btn, $('#bSettings'));

  /* The first time each screen is seen, the tour starts by itself (once the page has drawn). Not while something else has the person's attention. */
  const auto = () => { const t = which(); if (tour || seen(t) || document.hidden || (window.sfWelcome && window.sfWelcome.open())) return; if (t === 'story' && !shown($('#stage'))) return; start(t); };
  setTimeout(auto, 900);
  if (!own()) new MutationObserver(() => setTimeout(auto, 700)).observe(document.body, {attributes: true, attributeFilter: ['class']});
  window.sfGuide = {start, stop, auto};
})();
