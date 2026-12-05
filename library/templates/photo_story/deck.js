/* The words and structure of this presentation: the only file to edit for content. What follows the equals sign is strict JSON.
   The slide types, elements, animations and styles are listed in the presentation skill. */
window.DECK = {
  "title": "[Your story]",
  "style": "keynote",
  "transition": "fade",
  "autoplay": {
    "seconds": 6,
    "loop": true
  },
  "slides": [
    {
      "type": "title",
      "title": "[The title of your story]",
      "sub": "[When and where]",
      "notes": "[What the narrator says over the opening. Sound, then “Read every slide's notes aloud”.]"
    },
    {
      "type": "image",
      "title": "[The first moment]",
      "image": "",
      "alt": "[What the picture shows]",
      "notes": "[A sentence or two for the narrator.]"
    },
    {
      "type": "image",
      "title": "[The next moment]",
      "image": "",
      "alt": "[What the picture shows]",
      "side": "left",
      "text": "[A line beside the picture]",
      "notes": "[A sentence or two for the narrator.]"
    },
    {
      "type": "image",
      "title": "[Three from the same day]",
      "images": [
        {
          "src": "",
          "alt": "[What it shows]",
          "caption": "[A few words]"
        },
        {
          "src": "",
          "alt": "[What it shows]",
          "caption": "[A few words]"
        },
        {
          "src": "",
          "alt": "[What it shows]",
          "caption": "[A few words]"
        }
      ],
      "notes": "[A sentence or two for the narrator.]"
    },
    {
      "type": "video",
      "title": "[A moving moment]",
      "video": "",
      "caption": "[What it shows]",
      "notes": "[The deck waits for the video to end before moving on.]"
    },
    {
      "type": "quote",
      "text": "[Something somebody said that day]",
      "by": "[Who said it]",
      "notes": "[Say it as they said it.]"
    },
    {
      "type": "closing",
      "title": "[The last line]",
      "sub": "[Thanks, or a date to remember]",
      "notes": "[The narrator's closing words.]",
      "elements": [
        {
          "kind": "art",
          "art": "confetti",
          "x": 0,
          "y": 0,
          "w": 100,
          "h": 60,
          "anim": "fade",
          "back": true
        }
      ]
    }
  ]
};
